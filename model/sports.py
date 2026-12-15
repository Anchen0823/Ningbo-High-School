"""Outdoor sports facilities, in metres, with the long axis along local Y."""

from math import acos, asin, cos, pi, sin

from geom import beam, box, cyl, frame, group, line, poly


CHALK = '#fff9e6'
STEEL = '#275b62'
ENAMEL = '#faf8ee'
COURT = '#657eb2'
SURROUND = '#edaaa1'


def _rect(x, y, w, d, z, color):
    a, b = w / 2, d / 2
    poly([(x-a, y-b), (x+a, y-b), (x+a, y+b), (x-a, y+b)], z, color)


def _arc(x, y, r, start=0, end=2*pi, n=32):
    return [(x+r*cos(start+(end-start)*i/n), y+r*sin(start+(end-start)*i/n))
            for i in range(n+1)]


def _circle(x, y, r, z, width, n=32, color=CHALK):
    line(_arc(x, y, r, n=n)[:-1], z, width, color, closed=True)


def _goal():
    # 7.32 m between the posts, with a pitched net at the rear.
    for x in (-3.72, 3.72):
        cyl(x, 52.5, 1.385, .06, 2.51, ENAMEL, n=8)
        beam((x, 52.5, 2.63), (x, 53.35, 2.63), .06, ENAMEL)
        beam((x, 53.35, 2.63), (x, 54.55, .18), .06, ENAMEL)
        beam((x, 54.55, .18), (x, 52.5, .18), .08, ENAMEL)
    beam((-3.72, 52.5, 2.63), (3.72, 52.5, 2.63), .12, ENAMEL)
    net = '#d7e3d9'
    for i in range(-8, 9):
        x = i * 3.72 / 9
        beam((x, 52.5, 2.63), (x, 53.35, 2.63), .021, net)
        beam((x, 53.35, 2.63), (x, 54.55, .18), .021, net)
    for i in range(7):
        y, z = 54.55-i*.2, .18+i*2.45/6
        beam((-3.72, y, z), (3.72, y, z), .06 if i == 0 else .021, net)


def _pitch():
    for i in range(18):
        _rect(0, (i-8.5)*6, 68.35, 6, .129,
              '#669859' if i % 2 else '#76a35e')
    line([(-34, -52.5), (34, -52.5), (34, 52.5), (-34, 52.5)],
         .151, .18, CHALK, closed=True)
    _rect(0, 0, 68, .18, .154, CHALK)
    _circle(0, 0, 9.15, .161, .18, n=48)
    poly(_arc(0, 0, .27, n=12)[:-1], .159, CHALK)
    for angle in (0, pi):
        with frame(0, 0, angle):
            for x, y in ((20.16, 36), (9.16, 47)):
                line([(-x, 52.5), (-x, y), (x, y), (x, 52.5)], .157, .18, CHALK)
            d = asin(5.5/9.15)
            line(_arc(0, 41.5, 9.15, pi+d, 2*pi-d, 15), .164, .18, CHALK)
            poly(_arc(0, 41.5, .23, n=12)[:-1], .159, CHALK)
            for x, a in ((-34, 1.5*pi), (34, pi)):
                line(_arc(x, 52.5, 1, a, a+pi/2, 6), .158, .14, CHALK)
                cyl(x, 52.5, .93, .036, 1.6, ENAMEL, n=6)
                box(x+.19, 52.5, 1.61, .39, .035, .27, '#ffbd41')
            _goal()


def _jump_events():
    # Long jump runway and sand pit in the northern segment.
    for y in (59, 62.6):
        _rect(-3.6, y, 40, 1.45, .131, '#5491ae')
        for side in (-1, 1):
            _rect(-3.6, y+side*.675, 40, .085, .156, CHALK)
        _rect(14.95, y, .24, 1.26, .156, CHALK)
    _rect(20.7, 60.8, 8.6, 6.9, .132, '#e9dcca')
    _rect(20.7, 60.8, 8, 6.35, .147, '#dcb67e')
    # High jump mat, separate panels, upright standards, crossbar.
    _rect(0, -62, 22, 11.5, .131, '#d8c493')
    for x in (-2, 0, 2):
        box(x, -64, .54, 1.985, 4, .8, '#478ca0')
        box(x, -64, .97, 1.985, 4, .08, '#70b3bd')
    for x in (-2.05, 2.05):
        cyl(x, -61.85, 1.25, .055, 2.23, ENAMEL, n=8)
        box(x, -61.85, .19, .35, .8, .1, STEEL)
    beam((-2.2, -61.85, 1.8), (2.2, -61.85, 1.8), .05, '#f7c459')


def _lane_number(x, y, lane):
    # Seven-segment lane IDs, oriented for a runner on the home straight.
    segments = ('bc', 'abged', 'abgcd', 'fgbc', 'afgcd', 'afgedc', 'abc', 'abcdefg')
    for segment, px, py, w, d in (
        ('a', 0, -.45, .53, .09), ('b', -.24, -.225, .09, .38),
        ('c', -.24, .225, .09, .38), ('d', 0, .45, .53, .09),
        ('e', .24, .225, .09, .38), ('f', .24, -.225, .09, .38),
        ('g', 0, 0, .53, .09),
    ):
        if segment in segments[lane-1]:
            _rect(x+px, y+py, w, d, .157, CHALK)


def track():
    """400 m oval with 8 lanes, 105 x 68 m pitch, total 95 x 179.39 m."""
    straight = 84.39
    b, r, lane = straight/2, 36.5, 1.22

    def oval(radius):
        return (_arc(0, b, radius, 0, pi, 48) +
                _arc(0, -b, radius, pi, 2*pi, 48))

    poly(oval(47.5), .09, '#39759a')
    for side in (-1, 1):
        _rect(side*41.38, 0, 12.24, 150, .094, '#39759a')
    poly(oval(r+8*lane), .098, '#4887bc')
    _rect(-41.38, 6, lane*8, 127, .102, '#4887bc')
    poly(oval(r), .111, '#a4d0d3')
    poly(oval(r-.33), .119, '#4a947f')
    for i in range(9):
        radius = r + lane*i
        # Open on the west side, so the sprint and oval lane lines share one strip.
        path = (_arc(0, -b, radius, pi, 2*pi, 48) +
                _arc(0, b, radius, 0, pi, 48))
        line(path, .146, .115, CHALK)
        _rect(-radius, 6, .115, 127, .142, CHALK)
        if i < 8:
            _lane_number(-radius-lane/2, -b-1.2, i+1)
            if i:
                # Stagger measured 30 cm from the kerb, 20 cm from each outer line.
                a = pi + 2*pi*(lane*i-.1)/(radius+.2)
                line([(rad*cos(a), -b+rad*sin(a)) for rad in (radius, radius+lane)],
                     .156, .15, CHALK)
    for y in (-b, 100-b, 110-b):
        _rect(-41.38, y, 8*lane, .15, .161, CHALK)
    _pitch()
    _jump_events()


def _basket():
    box(0, 14.71, .36, 1, .55, .48, STEEL)
    box(0, 14.71, 1.93, .19, .18, 3.5, STEEL)
    beam((0, 14.71, 3.6), (0, 12.88, 3.6), .13, STEEL)
    beam((0, 14.71, 2.55), (0, 13.5, 3.6), .09, STEEL)
    box(0, 12.85, 3.59, 1.8, .08, 1.05, '#cee3dc')
    box(0, 12.80, 3.59, 1.69, .03, .94, ENAMEL)
    for x in (-.28, .28):
        box(x, 12.775, 3.415, .045, .024, .45, '#c95132')
    for z in (3.19, 3.64):
        box(0, 12.775, z, .52, .024, .045, '#c95132')
    box(0, 12.695, 3.165, .10, .22, .055, '#c95132')
    _circle(0, 12.425, .23, 3.165, .06, 12, '#e55425')
    _circle(0, 12.425, .15, 2.79, .025, 8, ENAMEL)
    for i in range(4):
        x, y = cos(i*pi/2), sin(i*pi/2)
        beam((.23*x, 12.425+.23*y, 3.16), (.15*x, 12.425+.15*y, 2.79),
             .022, ENAMEL)


def basketball():
    """15 x 28 m painted court on a shared apron."""
    _rect(0, 0, 15, 28, .11, COURT)
    poly(_arc(0, 0, 1.8, n=24)[:-1], .121, '#738ec2')
    line([(-7.5, -14), (7.5, -14), (7.5, 14), (-7.5, 14)],
         .141, .11, CHALK, closed=True)
    _rect(0, 0, 15.3, .11, .148, CHALK)
    _circle(0, 0, 1.8, .156, .11, 24)
    for angle in (0, pi):
        with frame(0, 0, angle):
            _rect(0, 11.1, 4.9, 5.8, .125, SURROUND)
            line([(-2.45, 14), (-2.45, 8.2), (2.45, 8.2), (2.45, 14)],
                 .15, .11, CHALK)
            _circle(0, 8.2, 1.8, .157, .11, 24)
            line(_arc(0, 12.425, 1.25, pi, 2*pi, 12), .156, .11, CHALK)
            a = acos(6.6/6.75)
            arc = _arc(0, 12.425, 6.75, pi+a, 2*pi-a, 28)
            line([(-6.6, 14), *arc, (6.6, 14)], .152, .11, CHALK)
            _basket()


def _volleyball():
    _rect(0, 0, 9, 18, .11, COURT)
    line([(-4.5, -9), (4.5, -9), (4.5, 9), (-4.5, 9)],
         .145, .105, CHALK, closed=True)
    for y in (-3, 0, 3):
        _rect(0, y, 9, .105, .154, CHALK)
    for x in (-5.1, 5.1):
        cyl(x, 0, 1.46, .065, 2.74, STEEL, n=8)
        cyl(x, 0, .66, .12, 1.14, '#4e83a4', n=8)
    for i in range(5):
        box(0, 0, 1.52+.25*i, 10.15, .03, .064 if i == 4 else .022,
            ENAMEL if i == 4 else STEEL)
    for x in range(-4, 5):
        box(x, 0, 2.02, .024, .022, 1, STEEL)


def _fence(length, bays, height):
    """Open rail & post silhouette, avoiding dense wire mesh at campus scale."""
    for i in range(bays+1):
        box(length*(i/bays-.5), 0, height/2, .1, .1, height, STEEL)
    for z in (.28, height*.55, height-.08):
        box(0, 0, z, length, .07, .07, STEEL)


def _courts():
    _rect(7, 142.5, 144, 57, .09, SURROUND)
    for i in range(8):
        with frame(-42+16*i, 155):
            basketball()
    for x in (-49.5, -37, -21, -8, 24.5, 37.5, 53.5, 65.5):
        with frame(x, 127):
            _volleyball()
    # Perimeter with a central break on the south side.
    with frame(7, 171):
        _fence(144, 36, 3.4)
    for x in (-65, 79):
        with frame(x, 142.5, pi/2):
            _fence(57, 14, 3.4)
    for x in (-30, 44):
        with frame(x, 114):
            _fence(70, 18, 3.4)
    for x in (-57, -28, 7, 44, 73):
        cyl(x, 138.1, 4, .115, 8, STEEL, n=10)
        box(x, 138.1, 8, .18, 1.5, .12, STEEL)
        for side in (-1, 1):
            box(x, 138.1+side*.75, 8.12, .95, .42, .24, STEEL)
            box(x, 138.1+side*.75, 7.98, .84, .35, .075, ENAMEL)


def _mini_pitch():
    _rect(0, 0, 37, 44, .09, '#417c57')
    for i in range(14):
        _rect(0, (i-6.5)*3, 35, 3, .116, '#599556' if i % 2 else '#77a466')
    line([(-13, -19), (13, -19), (13, 19), (-13, 19)],
         .144, .15, CHALK, closed=True)
    _rect(0, 0, 26, .15, .148, CHALK)
    _circle(0, 0, 3, .158, .15)
    for angle in (0, pi):
        with frame(0, 0, angle):
            line(_arc(-1.5, 19, 6, pi, 1.5*pi, 12) +
                 _arc(1.5, 19, 6, 1.5*pi, 2*pi, 12), .16, .15, CHALK)
            for x in (-1.55, 1.55):
                box(x, 19, 1.16, .1, .1, 2.08, ENAMEL)
                beam((x, 19, 2.15), (x, 20.25, .17), .06, ENAMEL)
            box(0, 19, 2.16, 3.2, .1, .1, ENAMEL)
            box(0, 20.25, .17, 3.15, .08, .08, ENAMEL)
            with frame(0, 22):
                _fence(37, 10, 5)
            with frame(18.5, 1.5, pi/2):
                _fence(41, 11, 5)


def _seat_paint(x, y, z, row):
    """Paint letter strokes in horizontal slices on the blue terraces."""
    t = row / 11
    strokes = [(-45, 2.25), (26, 1.9), (34, 1.9), (34-8*t, 1.95),
               (45 if row in (0, 1, 10, 11) else 41+8*t,
                10 if row in (0, 1, 10, 11) else 2.2)]
    for center, length in strokes:
        box(x, y+center, z, .82, length, .035, ENAMEL)
    # Heart assembled from symmetric strips, tip facing the track.
    half = (.45, 1.3, 2.35, 3.4, 4.15, 4.75, 5.15, 5.3, 5.25, 5, 4.65, 3.98)[row]
    gap = max(0, (row-8)*.53)
    for side in (-1, 1):
        box(x, y-26+side*(half+gap)/2, z, .82, half-gap, .035, '#ff9999')


def _stand():
    # A central metal roof between two open banks of seating.
    for row in range(12):
        x, z = 4.51-.82*row, .42+.38*row
        box(x, 0, z/2, .82, 110, z, '#d7d7cb')
        box(x, 0, z+.035, .82, 109.6, .07,
            '#749ec6' if row % 2 else '#8cafce')
        _seat_paint(x, 0, z+.085, row)
        for y in (-53.8, -37.5, -15, 15, 37.5, 53.8):
            box(x, y, z+.088, .82, 1.25, .04, '#e4dfd2')
            box(x-.205, y, z+.19, .41, 1.25, .19, '#e4dfd2')
    box(-5, 0, 2.4, .3, 110, 4.8, '#e2e0d3')
    box(-5, 0, 5.8, .1, 110, .09, STEEL)
    for y in range(-55, 56, 5):
        box(-5, y, 5.25, .12, .12, 1.1, STEEL)
    for y in range(-50, 51, 10):
        box(-5.18, y, 2.3, .1, 6.8, 1.65, '#596f7b')
        box(-5.32, y, 3.25, .6, 7.25, .17, ENAMEL)
        for d in (-1.7, 0, 1.7):
            box(-5.26, y+d, 2.3, .1, .09, 1.65, ENAMEL)

    for y in range(-15, 16, 5):
        box(-5.44, y, 4.85, .4, .42, 9.7, '#637784')
        beam((-5.44, y, 6.4), (.1, y, 9.1), .2, '#637784')
        beam((-5.44, y, 8.6), (6.7, y, 9.6), .17, '#637784')
        box(.55, y, 9.75, 12.6, .2, .3, ENAMEL)
        for i in range(5):
            p = -5.44+i*2
            beam((p, y, 9.62), (p+1, y, 8.67+.16*i), .095, ENAMEL)
            beam((p+1, y, 8.67+.16*i), (p+2, y, 9.62), .095, ENAMEL)
    box(.55, 0, 10, 12.85, 30.9, .24, '#a4c0d1')
    for x in (-5.91, 7.01):
        box(x, 0, 9.94, .12, 31, .45, ENAMEL)
    for y in range(-15, 16, 2):
        box(.55, y, 10.16, 12.85, .075, .09, '#d1dfe1')


def build():
    """Positions in the campus plan, not geographic north."""
    group('田径场 · 400 米跑道与足球场')
    with frame(71, 12):
        track()
    group('田径场 · 西看台')
    with frame(14, 12):
        _stand()
    group('篮球场与排球场')
    _courts()
    group('小足球场')
    with frame(99.5, 150):
        _mini_pitch()
