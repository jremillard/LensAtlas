"""Zoom lens, 2 elements, 4.55 to 10 mm, f/2.8 to 3.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d5, d8
    1: (44.3759, 5.9391, 9.69),
    2: (23.9531, 7.809, 9.69),
    3: (12.5747, 10.1, 9.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3432433, -7.083788e-06, -7.321164e-07, 4.050794e-09, -1.706982e-11),
    4: (18.93336, -0.001066922, -2.108772e-05, -1.079715e-06, -2.359874e-08),
    6: (63.47584, -3.276781e-08, -4.214695e-09, 3.071964e-10, 0.0),
}  # fmt: skip


def rows(d2, d5, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-206.252692, 2.0, 1.49241),  # 1
        (11.246203, d2, None),
        (INF, 1.631023, None),
        (-51.639923, 6.743478, 1.49241),
        (-6.438854, d5, None),  # 5
        (78410.607965, 0.0, 1001.0),
        (INF, 1.5, 1.49241),
        (INF, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094314A/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
