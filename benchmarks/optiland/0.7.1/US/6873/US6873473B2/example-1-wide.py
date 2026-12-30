"""Two-lens camera lens, wide angle position, f = 28.8 mm, F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, -0.0006102268, 0.0001320045, -5.459696e-05, 5.290771e-06, 2.136513e-06, -4.70913e-07, 2.424784e-08),
    5: (0.0, 4.13461e-05, -1.706174e-05, 5.126819e-06, -4.149921e-07, -1.939498e-09, 2.729591e-09, -1.170938e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.7488, 2.499, 1.5187),  # 1
    (INF, 2.161, None),
    (INF, 1.664, None),
    (-6.4847630117, 2.5, 1.49354),
    (-6.0952392098, 26.82, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6873473B2/example-1-wide")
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
out["bf"] = None  # this program cannot calculate it
out["lens_1_f"] = None  # this program cannot calculate it
out["lens_2_f"] = None  # this program cannot calculate it
print(json.dumps(out))
