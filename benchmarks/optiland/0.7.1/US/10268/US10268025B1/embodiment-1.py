"""US10268025B1/embodiment-1: miniature camera lens, 7 elements, 3.789 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.789 / 2.2
HALF_FIELD = 38.395

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.5259, 0.21, (1.6713, 19.24)),
    (1.2209, 0.08, None),
    (2.5408, 0.685, (1.713, 53.94)),
    (-61.9887, 0.03, None),  # 5
    (3.1861, 0.21, (1.6713, 19.24)),
    (2.7352, 0.423, None),
    (10.5007, 0.447, (1.6713, 19.24)),
    (4.6138, 0.26, None),
    (-7.2891, 0.931, (1.713, 53.94)),  # 10
    (-1.198, 0.03, None),
    (-53.5993, 0.209, (1.5352, 56.09)),
    (17.1384, 0.287, None),
    (45.4257, 0.28, (1.5352, 56.09)),
    (1.271, 0.706, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.5595, -5.6236e-02, -4.4667e-02, 6.1382e-02, -2.1061e-01, 2.9138e-01, -2.2683e-01, 8.7388e-02),
    3: (-3.4537, -5.8009e-02, -7.644e-02, -1.8728e-01, 5.377e-01, -6.3909e-01, 4.0065e-01, -1.0433e-01),
    4: (-12.96, 6.0247e-02, -6.8159e-02, 2.0433e-02, 1.5723e-01, -7.6253e-02, -1.1853e-01, 7.7818e-02),
    5: (-99.792, 3.9157e-05, -7.5835e-02, 4.2092e-01, -4.3179e-01, 1.6974e-01, -1.6902e-01, 5.117e-02),
    6: (0.0, -3.1505e-02, -1.9355e-01, 4.8194e-01, -5.5874e-01, 2.7554e-01, -2.2582e-01, 3.7721e-02),
    7: (0.0, -5.1493e-02, -5.5603e-02, -1.3475e-02, 1.5425e-01, -9.1664e-02, -2.3518e-01, 2.132e-01),
    8: (-99.066, -1.123e-01, -1.1436e-02, -1.8065e-02, 3.801e-02, 2.6872e-02, -3.3461e-02, 9.5836e-03),
    9: (5.471, -9.2358e-02, 2.2114e-03, 2.5258e-03, 5.6779e-04, 2.0936e-03, -9.3758e-04, -1.077e-04),
    10: (2.7938, 1.1143e-02, 2.3589e-02, -8.8902e-03, -2.8074e-04, 8.8919e-04, 1.284e-05, -8.3665e-05),
    11: (-3.8323, -6.334e-02, 3.1123e-02, -7.8761e-04, -3.6411e-04, -7.881e-05, -1.7104e-05, 6.455e-06),
    12: (110.86, -1.5799e-02, 1.6014e-03, -3.4303e-04, -3.1271e-04, 9.6106e-06, 6.4267e-06, 9.8455e-07),
    13: (49.931, -5.6596e-04, 7.9973e-05, -2.8125e-05, -1.1252e-06, 1.6963e-07, -2.6896e-07, -1.1454e-07),
    14: (99.015, -5.0632e-03, -1.4487e-04, 6.5903e-05, 3.2192e-06, -1.015e-06, -3.2159e-07, -2.977e-08),
    15: (-7.174, -2.2675e-02, 2.6683e-03, -2.6773e-04, -5.0526e-06, 5.9168e-07, 1.1953e-07, -3.2748e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10268025B1/embodiment-1")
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
