"""Wide-angle lens, 7 elements, 1.493 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.076  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.0055352, 0.00062754, 0.00017277, -6.0125e-06, -2.8063e-06),
    6: (-31.188548, -0.001468, -0.0019551, 0.0017968, -0.00042798, 8.712e-05),
    10: (0.0, -0.0051674, -0.003006, 0.0045413, -0.0019708, 0.0001554),
    11: (0.0, -0.067613, 0.020916, -0.011965, 0.0046629, -0.00043022),
    12: (0.0, -0.030587, 0.01084, -0.0027738, 0.00050917, -8.1275e-05),
    13: (-7.161578, -0.0045768, 0.00083462, -0.00038943, 7.8644e-05, -8.9361e-06),
    14: (0.0, 0.0017889, -9.1603e-05, -3.9052e-05, 1.7705e-06, 4.2037e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.0, 1.0, 1.8),  # 1
    (3.5, 2.25, None),
    (11.7, 0.6, 1.77),
    (2.3, 1.57, None),
    (-5.3, 0.84, 1.54),  # 5
    (9.5, 0.4, None),
    (4.0, 2.1, 1.92),
    (54.7, 0.1, None),
    (INF, 0.15, None),
    (3.5, 2.1, 1.54),  # 10
    (-1.8, 0.58, 1.64),
    (10.6, 0.5, None),
    (3.3, 2.4, 1.59),
    (-4.5, 0.1, None),
    (INF, 0.55, 1.52),  # 15
    (INF, 0.5, None),
    (INF, 0.4, 1.52),
    (INF, 1.8, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12443010B2/table-4")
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
