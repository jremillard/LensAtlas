"""Camera lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    5: (0.0670402, 0.00167251, -1.52668e-06, 6.66687e-09, -1.89122e-12, -5.57504e-16),
    9: (-0.392918, 0.00229154, -1.52542e-05, -8.7094e-09, -4.69354e-12, -1.00014e-15),
    10: (-0.697485, -0.00707438, -5.37757e-06, 2.2813e-08, 1.49788e-12, -4.8233e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.445, 5.71, 1.51633),  # 1
    (44.023, 2.86, None),
    (-79.101, 1.43, 1.80518),
    (87.924, 4.82, None),
    (49.782, 2.68, 1.492),  # 5
    (80.35, 0.33, None),
    (64.774, 5.0, 1.62004),
    (-63.214, 12.52, None),
    (-14.116, 2.28, 1.492),
    (-66.805, 54.11, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-30")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
