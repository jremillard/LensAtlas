"""Camera lens, 5 elements, 14.018 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-8.3387, 0.00011188, -2.5878e-05, 6.6601e-07, -1.9024e-08, 2.9249e-10),
    2: (-0.4497, -0.00072148, -9.4785e-06, 2.4955e-07, -1.0095e-08, 2.2587e-10),
    4: (-0.0386, -8.9677e-05, 2.144e-07, -1.8017e-08, 6.869e-10, -5.078e-12),
    5: (-1.261, 0.00016358, 4.7916e-08, -1.2747e-08, 7.1537e-10, -5.9593e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.1342, 1.9323, 1.55),  # 1
    (8.5121, 1.9601, None),
    (INF, 4.5332, None),
    (10.7852, 4.4772, 1.63),
    (-14.3149, 0.1, None),  # 5
    (28.992, 3.1828, 1.62),
    (-12.0265, 2.0968, 1.67),
    (6.2599, 0.8561, None),
    (8.6319, 4.5779, 1.84),
    (10.0612, 1.0, None),  # 10
    (INF, 0.55, 1.52),
    (INF, 1.8764, None),
    (INF, 0.5, 1.52),
    (INF, 0.125, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-26")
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
