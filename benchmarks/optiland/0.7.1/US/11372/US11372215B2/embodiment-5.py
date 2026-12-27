"""US11372215B2/embodiment-5: miniature camera lens, 7 elements, 6.275 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.275 / 1.88
HALF_FIELD = 41.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.725, None),  # 1: stop
    (2.17466, 0.939, (1.4959, 81.66)),
    (7.44012, 0.182, None),
    (11.14066, 0.3, (1.67, 19.39)),
    (7.36007, 0.482, None),  # 5
    (-35.78994, 0.312, (1.67, 19.39)),
    (-30.09291, 0.03, None),
    (-11.36204, 0.458, (1.5444, 55.82)),
    (-11.38322, 0.501, None),
    (22.04782, 0.432, (1.67, 19.39)),  # 10
    (18.42378, 0.429, None),
    (4.71601, 0.609, (1.5444, 55.82)),
    (11.77446, 0.894, None),
    (38.21325, 0.676, (1.5346, 55.7)),
    (2.79924, 0.55, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.199, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.15104, -1.5339e-02, 4.9136e-02, -9.7687e-02, 1.1883e-01, -9.1667e-02, 4.5004e-02, -1.3616e-02, 2.314e-03, -1.6894e-04),
    3: (0.0, -6.0682e-03, 2.7875e-02, -6.4121e-02, 9.3516e-02, -8.4099e-02, 4.7362e-02, -1.6331e-02, 3.1771e-03, -2.6928e-04),
    4: (0.0, 5.3969e-03, -1.5329e-02, 5.1571e-02, -7.2223e-02, 6.0634e-02, -3.1143e-02, 9.5236e-03, -1.5354e-03, 9.4339e-05),
    5: (0.0, 8.5947e-03, -1.8726e-02, 8.1848e-02, -1.6261e-01, 2.0155e-01, -1.5905e-01, 7.7853e-02, -2.1528e-02, 2.5876e-03),
    6: (0.0, -4.1045e-03, -1.6803e-01, 4.115e-01, -6.4963e-01, 6.6696e-01, -4.471e-01, 1.8851e-01, -4.5198e-02, 4.7014e-03),
    7: (0.0, 1.4137e-01, -4.7353e-01, 7.0239e-01, -6.5303e-01, 3.9212e-01, -1.5334e-01, 3.8578e-02, -5.7916e-03, 4.0317e-04),
    8: (0.0, 2.1389e-01, -5.4742e-01, 7.7488e-01, -6.8546e-01, 3.9108e-01, -1.4397e-01, 3.3231e-02, -4.4053e-03, 2.5748e-04),
    9: (0.0, 1.9336e-02, -4.0005e-02, 3.4178e-02, -1.7338e-02, 6.5516e-03, -2.4164e-03, 7.6852e-04, -1.4394e-04, 1.0855e-05),
    10: (0.0, 1.1969e-02, -2.9746e-02, 1.104e-02, 3.5795e-03, -7.0186e-03, 3.787e-03, -1.0471e-03, 1.494e-04, -8.6622e-06),
    11: (0.0, 1.4143e-02, -4.0976e-02, 3.1254e-02, -1.543e-02, 4.9327e-03, -1.02e-03, 1.3174e-04, -9.6162e-06, 3.0105e-07),
    12: (0.0, 1.6503e-02, -3.1556e-02, 1.3874e-02, -3.7921e-03, 6.5766e-04, -7.1724e-05, 4.8022e-06, -1.8173e-07, 2.991e-09),
    13: (0.0, 3.3413e-02, -2.7563e-02, 9.0149e-03, -1.8961e-03, 2.5707e-04, -2.1912e-05, 1.1378e-06, -3.3125e-08, 4.1767e-10),
    14: (0.0, -4.6957e-02, 6.9588e-03, -1.0329e-03, 1.7795e-04, -2.0633e-05, 1.4309e-06, -5.8569e-08, 1.3225e-09, -1.2829e-11),
    15: (-1.0, -5.9021e-02, 1.321e-02, -2.516e-03, 3.4072e-04, -3.0811e-05, 1.8076e-06, -6.621e-08, 1.3819e-09, -1.2587e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11372215B2/embodiment-5")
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
