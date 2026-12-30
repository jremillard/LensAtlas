"""Wide-angle lens, 7 elements, 1.219 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-2.51674, -0.00883375, 0.000649374, -1.54212e-05, 1.89715e-07, 0.0, 0.0),
    4: (-1.67908, -0.00140796, 0.0412485, -0.0329642, 0.0131871, -0.00273514, 0.000236932),
    5: (-0.121335, -0.0258259, -0.00199024, 0.00260442, -0.000239229, -1.34352e-05, 3.55303e-23),
    6: (-1.69983, -0.0167544, 0.000997799, 0.000684074, -0.000128885, 2.89854e-06, 3.55456e-23),
    10: (137.896, 0.0120646, -0.0182018, 0.00598065, -0.000685563, -1.53803e-05, 3.55492e-23),
    11: (-0.540729, 0.124227, -0.0809833, 0.02281, -0.00263911, 5.60579e-05, 3.55553e-23),
    12: (-0.540729, 0.124227, -0.0809833, 0.02281, -0.00263911, 5.60579e-05, 3.55553e-23),
    13: (-15.7934, -0.0298131, 0.00735249, -0.00101434, 6.29967e-05, 1.10828e-20, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.21, 0.9992, 1.8042),  # 1
    (4.4726, 2.1876, None),
    (3.9156, 0.8047, 1.53345),
    (1.2058, 2.4773, None),
    (-2.8723, 1.3, 1.65521),  # 5
    (-2.374, 0.7329, None),
    (INF, 0.0439, None),
    (6.3167, 2.2205, 1.618),
    (-3.1688, 0.2365, None),
    (-24.6112, 0.7066, 1.65521),  # 10
    (2.0302, 0.005, 1.56732),
    (2.0302, 2.7741, 1.53345),
    (-3.0921, 1.332, None),
    (INF, 0.7, 1.5168),
    (INF, 0.125, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11467374B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
