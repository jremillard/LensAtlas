"""Miniature camera lens, 5 elements, 3.58 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.6539, 0.25089, -0.2733, 0.34514, -0.55748, 0.59544, -0.38856),
    3: (-49.861, 0.071462, -5.3587e-05, -0.48162, 0.34235, 0.26551, -0.30024),
    4: (-44.2, 0.1131, -0.1015, -0.061365, -0.26477, 0.85856, -0.48607),
    5: (-50.0, 0.085394, -0.26202, 0.3762, -0.50021, 0.3675, -0.15325),
    6: (-28.887, -0.29105, -0.35404, 0.40276, -0.11444, -0.022031, 0.0),
    7: (-34.073, -0.035751, -0.27637, 0.33708, -0.066294, -0.00069544, 0.0),
    8: (-17.986, -0.027174, 0.07044, -0.26542, 0.35026, -0.19067, 0.038266),
    9: (-3.5113, -0.16493, 0.1613, -0.14959, 0.086366, -0.020065, 0.00096608),
    10: (-55.539, -0.071712, -0.0091102, 0.021507, -0.0074391, 0.0010934, -6.0807e-05),
    11: (-5.8131, -0.076893, 0.029708, -0.0095702, 0.0020066, -0.00023676, 1.155e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.2, None),  # 1
    (1.534, 0.521, 1.544),
    (-7.848, 0.046, None),
    (-3.916, 0.25, 1.634),
    (-46.33, 0.425, None),  # 5
    (-3.244, 0.25, 1.634),
    (-8.919, 0.225, None),
    (-2.63, 0.943, 1.544),
    (-0.795, 0.135, None),
    (9.277, 0.497, 1.535),  # 10
    (0.873, 0.5, None),
    (INF, 0.3, 1.517),
    (INF, 0.584, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8736978B2/example-8")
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
