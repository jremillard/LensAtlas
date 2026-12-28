"""US12025777B2/embodiment-4: miniature camera lens, 8 elements, 4.52 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.52 / 1.72
HALF_FIELD = 43.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (270.847, 0.27, (1.545, 56.1)),  # 1
    (10.791, 0.3, None),
    (2.425, 0.896, (1.545, 56.1)),
    (-24.552, -0.05, None),
    (INF, 0.1, None),  # 5: stop
    (3.459, 0.25, (1.669, 19.5)),
    (2.276, 0.412, None),
    (INF, -0.008, None),
    (6.037, 0.325, (1.669, 19.5)),
    (4.93, 0.05, None),  # 10
    (12.159, 0.686, (1.544, 56)),
    (-9.179, 0.5, None),
    (-48.786, 0.38, (1.562, 44.6)),
    (13.989, 0.05, None),
    (1.794, 0.416, (1.544, 56)),  # 15
    (2.937, 0.88, None),
    (2.649, 0.435, (1.534, 56)),
    (1.358, 0.478, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.176, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, -1.1987e-02, 8.4797e-03, -2.0851e-03, 3.4272e-04, -3.7665e-05, 2.3938e-06, -8.8851e-08, 0.0, 0.0),
    2: (-49.486, -1.4064e-02, 1.1772e-02, -4.216e-04, -1.5855e-03, 8.2339e-04, -1.7744e-04, 1.5069e-05, 0.0, 0.0),
    3: (-0.19066, -9.9509e-03, 4.0436e-03, -2.0246e-03, 8.0604e-04, -2.565e-04, 3.2223e-05, 0.0, 0.0, 0.0),
    4: (-17.306, 2.0167e-03, -1.9885e-02, 2.1338e-02, -1.2409e-02, 3.5944e-03, -3.41e-04, -2.659e-05, 0.0, 0.0),
    6: (-22.233, 2.7861e-02, -4.6382e-02, 4.1514e-02, -1.7873e-02, 2.944e-03, 4.7843e-05, 0.0, 0.0, 0.0),
    7: (-5.322, 9.2335e-03, -1.1788e-03, 1.8949e-03, 4.5325e-03, -4.0087e-03, 9.8245e-04, -1.2922e-05, 0.0, 0.0),
    9: (-10.73, -2.0625e-02, -9.9223e-03, 1.2862e-02, -1.1076e-02, 5.2733e-03, -9.9572e-04, 0.0, 0.0, 0.0),
    10: (-3.7209, 1.4296e-03, -4.2875e-02, 3.8599e-02, -2.1949e-02, 6.9383e-03, -8.5898e-04, 0.0, 0.0, 0.0),
    11: (13.924, 2.6404e-02, -4.4164e-02, 3.2962e-02, -1.4716e-02, 3.6946e-03, -3.7526e-04, 0.0, 0.0, 0.0),
    12: (-80.0, -6.0557e-03, -2.2116e-02, 2.3944e-02, -1.6818e-02, 7.7641e-03, -2.0173e-03, 2.132e-04, 0.0, 0.0),
    13: (-80.0, 5.3593e-02, -6.3221e-02, 4.155e-02, -1.9e-02, 4.7873e-03, -5.7691e-04, 1.9848e-05, 0.0, 0.0),
    14: (-1.0, -7.2899e-02, 3.4007e-02, -1.1446e-02, 1.8374e-03, -4.3193e-04, 1.4969e-04, -2.1485e-05, 8.9359e-07, 0.0),
    15: (-5.0427, 1.5479e-03, -3.3854e-03, -9.5371e-03, 5.4492e-03, -1.6533e-03, 2.9505e-04, -2.7378e-05, 1.0036e-06, 0.0),
    16: (-0.30137, 4.4411e-02, -4.4392e-02, 1.3295e-02, -2.2662e-03, 2.3347e-04, -1.3951e-05, 4.043e-07, -2.977e-09, 0.0),
    17: (-13.954, -1.2086e-01, 2.8586e-02, -1.1062e-03, -6.1053e-04, 1.252e-04, -1.1067e-05, 4.8507e-07, -8.5698e-09, 0.0),
    18: (-4.0666, -8.5976e-02, 3.618e-02, -1.1612e-02, 2.7222e-03, -4.4407e-04, 4.7019e-05, -3.0179e-06, 1.0592e-07, -1.5557e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12025777B2/embodiment-4")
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
