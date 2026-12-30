"""Catadioptric wafer inspection lens NA 0.9, 51x to 200x, deep UV. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 51
EPD = 0.28  # no value depends on it
DISTANCE = 1.0  # of the object

POSITIONS = {  # d2, d16
    1: (891.114779, 24.836695),
    2: (351.785675, 45.783458),
    3: (614.520711, 31.872397),
    4: (206.584307, 62.379347),
    5: (296.470199, 50.820711),
    6: (1236.9, 19.999931),
}


def rows(d2, d16):
    """Surfaces 1 to 78: radius, thickness, index."""
    return [
        (INF, 1.0, 1.499683),  # 1
        (INF, d2, None),
        (59.450385, 5.0, 1.499683),
        (-1745.7, 1.080258, None),
        (61.38809, 4.677209, 1.462093),  # 5
        (43.400397, 3.99999, None),
        (-67.584808, 3.5, 1.462093),
        (29.084321, 5.537136, None),
        (-49.94801, 4.5, 1.499683),
        (-22.724739, 0.5, None),  # 10
        (-24.764628, 3.5, 1.462093),
        (39.608522, 1.54297, None),
        (35.011707, 10.5, 1.462093),
        (-22.233419, 0.398878, None),
        (-21.589187, 4.0, 1.499683),  # 15
        (-48.079858, d16, None),
        (96.238996, 3.0, 1.499683),
        (27.475806, 0.999763, None),
        (28.179013, 7.0, 1.462093),
        (-310.011303, 45.0, None),  # 20
        (INF, 0.0, 1.499683),
        (INF, 45.0, None),
        (132.95507, 9.0, 1.462093),
        (-25.058065, 0.811624, None),
        (-22.198039, 3.5, 1.499683),  # 25
        (55.712175, 1.290303, None),
        (54.717907, 12.0, 1.462093),
        (-26.79573, 7.618909, None),
        (-26.643042, 4.0, 1.499683),
        (-510.111639, 60.796749, None),  # 30
        (174.813124, 5.0, 1.499683),
        (194.464055, 25.852159, None),
        (184.671264, 7.0, 1.462093),
        (-130.812492, 53.467151, None),
        (-59.291287, 6.0, 1.499683),  # 35
        (-71.638774, 118.805657, None),
        (142.188173, 5.0, 1.499683),
        (43.172792, 0.998466, None),
        (44.227329, 8.0, 1.462093),
        (-345.075305, 248.143934, None),  # 40
        (786.044822, 5.0, 1.499683),
        (72.053664, 2.0, None),
        (218.116078, 9.0, 1.462093),
        (-67.470371, 75.0, None),
        (43.226041, 5.999955, 1.499683),  # 45
        (19.461291, 13.37305, None),
        (-18.548485, 9.9994, 1.499683),
        (-24.506234, 1.0, None),
        (45.511417, 9.0, 1.499683),
        (-246.999546, 2.999903, None),  # 50
        (INF, 0.0, None),
        (23.470481, 8.19384, 1.499683),
        (50.619563, 9.373014, None),
        (-40.715354, 4.999815, 1.499683),
        (-45.281976, 5.467608, None),  # 55
        (250.620254, 8.217996, 1.499683),
        (-65.552007, 10.542322, None),
        (-17.835746, 3.0, 1.499683),
        (-35.935016, 0.1, None),
        (19.875853, 6.98767, 1.462093),  # 60
        (-36.542971, 0.1, None),
        (70.500753, 2.0, 1.499683),
        (5.178714, 0.02, None),
        (5.178714, 3.0, 1.462093),
        (-79.527343, 7.0, None),  # 65
        (INF, 9.328517, None),
        (94.992559, 11.0, 1.499683),
        (73.37182, 29.913468, None),
        (1210.5, 10.0, 1.499683),
        (INF, -10.0, "mirror"),  # 70
        (1210.5, -29.913468, None),
        (73.37182, -11.0, 1.499683),
        (94.992559, -9.328517, None),
        (73.640257, 9.328517, "mirror"),
        (94.992559, 11.0, 1.499683),  # 75
        (73.37182, 29.913468, None),
        (1210.5, 10.0, 1.499683),
        (INF, 1.5, None),  # 78
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6362923B1/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = abs(magnification(lens))
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["magnification_4"] = abs(magnification(lens))
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["magnification_5"] = abs(magnification(lens))
table = rows(*POSITIONS[6])
lens = build(table, distance=DISTANCE)
out["magnification_6"] = abs(magnification(lens))
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
out["bf_4"] = None  # this program cannot calculate it
out["bf_5"] = None  # this program cannot calculate it
out["bf_6"] = None  # this program cannot calculate it
print(json.dumps(out))
