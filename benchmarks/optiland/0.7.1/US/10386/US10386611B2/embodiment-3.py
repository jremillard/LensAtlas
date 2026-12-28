"""US10386611B2/embodiment-3: miniature camera lens, 7 elements, 3.811 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.811 / 2.2
HALF_FIELD = 38.34

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.15, None),  # 1: stop
    (-4.0857, 0.209, (1.6713, 19.24)),
    (-4.9938, 0.027, None),
    (3.4608, 0.527, (1.883, 40.81)),
    (-9.5185, 0.03, None),  # 5
    (18.2575, 0.217, (1.6713, 19.24)),
    (4.8179, 0.666, None),
    (11.76, 0.364, (1.6713, 19.24)),
    (4.9969, 0.14, None),
    (-4.5651, 1.014, (1.5352, 56.09)),  # 10
    (-0.937, 0.03, None),
    (-3.4181, 0.21, (1.883, 40.81)),
    (-15.0907, 0.03, None),
    (2.9848, 0.732, (1.5352, 56.09)),
    (1.1288, 0.636, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (15.396, -1.7783e-02, 3.6005e-02, 5.0885e-02, -1.0656e-01, 2.594e-01, -3.1533e-01, 1.5522e-01),
    3: (22.406, -7.8483e-02, 1.7257e-01, -2.3508e-01, 4.5531e-01, -5.3451e-01, 3.1326e-01, -6.3814e-02),
    4: (-18.123, 6.6525e-03, -1.4733e-02, -1.423e-02, 8.9754e-04, -1.8744e-03, 1.6334e-02, -2.0324e-02),
    5: (-75.628, -1.8308e-02, -2.7463e-01, 4.5504e-01, -3.57e-01, 2.0247e-01, -1.3027e-01, 4.3371e-02),
    6: (0.0, -5.7928e-02, -2.7136e-01, 5.6277e-01, -4.5554e-01, 2.8546e-01, -2.2249e-01, 8.3718e-02),
    7: (0.0, -8.3399e-02, -4.6234e-03, 4.6315e-02, -7.9182e-02, 7.2405e-02, -6.0538e-02, 2.149e-02),
    8: (46.222, -1.562e-01, -9.1125e-03, -3.2017e-02, 2.1515e-02, 2.2006e-02, -3.1204e-02, 1.212e-02),
    9: (6.6801, -1.2427e-01, 1.1206e-02, 2.509e-03, 1.1528e-03, 2.693e-03, -6.0625e-04, 1.8597e-05),
    10: (3.076, 1.7406e-02, 2.4735e-02, -7.5747e-03, -3.0017e-05, 7.5389e-04, -5.0637e-05, -2.6193e-05),
    11: (-3.6397, -6.7434e-02, 3.0993e-02, -1.068e-03, -5.2444e-04, -9.6702e-05, -1.0677e-06, 1.1488e-05),
    12: (-72.146, -3.9733e-02, 7.4865e-04, 2.1674e-04, -1.3447e-04, 1.0873e-04, 1.8169e-05, -4.9567e-06),
    13: (32.606, -1.0707e-02, 8.2091e-04, 1.1575e-04, 2.5655e-05, 4.1311e-06, 4.0304e-07, 2.21e-07),
    14: (-69.898, 2.2832e-03, -1.133e-03, 8.4225e-06, 1.5785e-05, 1.9049e-06, 5.7472e-08, -5.7192e-08),
    15: (-7.6159, -1.9648e-02, 3.1058e-03, -3.0504e-04, -1.6172e-07, 1.0822e-06, 1.6998e-07, -2.1489e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10386611B2/embodiment-3")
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
