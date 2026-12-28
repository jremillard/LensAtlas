"""US11815661B2/embodiment-5: miniature camera lens, 9 elements, 6.88 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.88 / 1.86
HALF_FIELD = 40.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.78, None),  # 1: stop
    (2.572, 0.922, (1.545, 56.1)),
    (14.128, 0.084, None),
    (9.5, 0.26, (1.686, 18.4)),
    (4.959, 0.502, None),  # 5
    (15.857, 0.253, (1.686, 18.4)),
    (14.038, 0.149, None),
    (-405.239, 0.493, (1.544, 56)),
    (-59.477, 0.242, None),
    (-80.706, 0.429, (1.544, 56)),  # 10
    (-7.671, 0.068, None),
    (-7.959, 0.363, (1.566, 37.4)),
    (-43.717, 0.555, None),
    (9.881, 0.47, (1.584, 28.2)),
    (5.769, 0.278, None),  # 15
    (3.922, 0.819, (1.544, 56)),
    (-55.685, 0.654, None),
    (-7.7, 0.703, (1.534, 55.9)),
    (4.065, -0.1, None),
    (INF, 0.6, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.297, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.56566, 7.8347e-04, 7.7926e-03, -6.2103e-03, 3.5498e-03, -1.3221e-03, 2.9667e-04, -2.9511e-05, 0.0, 0.0),
    3: (-28.885, -2.0682e-02, 4.7768e-02, -4.6383e-02, 2.5191e-02, -7.7392e-03, 1.2632e-03, -8.6834e-05, 0.0, 0.0),
    4: (-0.072532, -3.1599e-02, 5.8956e-02, -5.0433e-02, 2.3485e-02, -5.4609e-03, 5.0984e-04, 0.0, 0.0, 0.0),
    5: (2.0743, -3.0049e-02, 5.176e-02, -4.9917e-02, 2.5983e-02, -6.5142e-03, 6.4891e-04, 0.0, 0.0, 0.0),
    6: (-24.328, -3.5614e-02, 1.964e-02, -2.5961e-02, 1.7139e-02, -4.3544e-03, 3.158e-04, 0.0, 0.0, 0.0),
    7: (16.02, -2.3027e-02, -5.5014e-03, 5.6989e-03, -2.3741e-03, 1.2774e-03, -2.3632e-04, 0.0, 0.0, 0.0),
    8: (-1.0, 1.3072e-03, 3.2335e-03, -3.1522e-02, 3.9362e-02, -2.4872e-02, 8.2524e-03, -1.2604e-03, 6.1693e-05, 0.0),
    9: (99.0, 1.5176e-02, -5.5038e-02, 4.9814e-02, -2.475e-02, 5.442e-03, -8.6327e-06, -1.5404e-04, 1.4423e-05, 0.0),
    10: (-1.0, 1.69e-03, 2.4326e-02, -1.3324e-01, 1.6963e-01, -1.1434e-01, 4.562e-02, -1.0723e-02, 1.3724e-03, -7.3931e-05),
    11: (5.667, 8.4922e-02, -1.1423e-01, 6.6483e-02, -2.3474e-02, 5.4765e-03, -8.1761e-04, 6.9555e-05, -2.5281e-06, 0.0),
    12: (4.2117, 3.4093e-02, -7.6456e-02, 6.0197e-02, -2.696e-02, 7.629e-03, -1.3463e-03, 1.3407e-04, -5.6937e-06, 0.0),
    13: (-1.0, -2.7692e-02, -1.6328e-02, 2.3275e-02, -1.2813e-02, 3.8901e-03, -6.8148e-04, 6.8282e-05, -3.6191e-06, 7.8024e-08),
    14: (-3.8796, 1.0717e-02, -2.8055e-02, 1.5339e-02, -4.8952e-03, 8.4051e-04, -7.5709e-05, 3.3212e-06, -5.3791e-08, 0.0),
    15: (-35.986, -2.8509e-03, -1.8493e-02, 1.0854e-02, -3.3441e-03, 5.7224e-04, -5.425e-05, 2.6698e-06, -5.3626e-08, 2.9645e-11),
    16: (-1.1267, -3.0912e-02, -4.6032e-03, 2.9246e-03, -8.1422e-04, 1.6519e-04, -2.3768e-05, 2.1385e-06, -1.0461e-07, 2.1081e-09),
    17: (-1.0, 9.1996e-03, -9.8767e-03, 2.6064e-03, -4.3533e-04, 5.5892e-05, -5.7354e-06, 4.1194e-07, -1.7038e-08, 2.9689e-10),
    18: (-0.22746, -4.0964e-02, 1.1439e-02, -2.0935e-03, 2.7829e-04, -2.47e-05, 1.4029e-06, -4.8901e-08, 9.5275e-10, -7.9459e-12),
    19: (-1.0293, -3.7444e-02, 6.5158e-03, -7.5004e-04, 5.2996e-05, -2.0772e-06, 2.6723e-08, 1.0583e-09, -4.4908e-11, 4.951e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11815661B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
