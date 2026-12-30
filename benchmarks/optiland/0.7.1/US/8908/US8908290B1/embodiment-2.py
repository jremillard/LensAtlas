"""Wide-angle lens, 6 elements, 3.87 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.4137, -0.031992, 0.0022143, 0.030714, -0.13239, 0.14023, -0.053363),
    3: (-4.1975, -0.1022, 0.054128, -0.052579, -0.00090412, 0.00774, -0.0017595),
    4: (-3.8041, -0.055054, 0.052899, -0.022095, -0.043465, 0.043289, -0.014604),
    5: (-4.6939, -0.02354, 0.0011852, 0.01274, -0.024141, 0.012678, -0.0027779),
    6: (-0.02745, -0.03396, -0.0095768, 0.012717, -0.02433, 0.010971, -0.0012536),
    7: (3.6247, 0.0035762, -0.023037, -0.0095662, 0.021658, -0.013847, 0.0028439),
    8: (-1.5108, 0.23931, -0.42108, 0.424, -0.22113, 0.058817, -0.0063618),
    9: (-1.8885, 0.058079, -0.10435, 0.088102, -0.031489, 0.0053666, -0.00036618),
    10: (-10.951, -0.0089732, 0.0048719, -0.0030079, 0.00087102, -0.00013138, 7.1031e-06),
    11: (-0.26475, 0.044883, -0.010181, 3.8949e-05, 0.00035471, -5.5686e-05, 2.5418e-06),
    12: (-3.6611, -0.049741, -0.0062306, 0.0037954, -0.00054785, 3.4242e-05, -8.0818e-07),
    13: (-2.3829, -0.06336, 0.011908, -0.0014815, 0.0001169, -4.9938e-06, 8.4232e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.07, None),  # 1
    (3.487, 0.255, 1.632),
    (2.949, 0.147, None),
    (1.869, 0.356, 1.544),
    (2.397, 0.176, None),  # 5
    (3.706, 0.809, 1.544),
    (-4.417, 0.486, None),
    (-0.928, 0.467, 1.64),
    (-2.238, 0.05, None),
    (2.036, 1.538, 1.544),  # 10
    (-4.352, 0.099, None),
    (1.375, 0.359, 1.607),
    (0.95, 0.8, None),
    (INF, 0.375, 1.517),
    (INF, 0.435, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8908290B1/embodiment-2")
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
