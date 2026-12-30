"""Zoom lens, 7 elements, 29 to 112 mm, f/5.3 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (3.51, 10.46, 8.300301),
    2: (5.25, 3.59, 31.376778),
    3: (0.25, 2.03, 75.050446),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 7.095e-06, 7.422e-08, 0.0),
    8: (0.0, 6.396e-05, -7.571e-08, 9.337e-10),
    10: (0.0, 5.483e-05, -3.621e-08, 4.952e-09),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-18.552, 1.2, 1.77),  # 1
        (-145.55, 1.75, 1.7214),
        (-65.528, d3, None),
        (16.367, 4.56, 1.48749),
        (-10.651, 1.5, 1.84499),  # 5
        (-66.271, 0.58, None),
        (47.302, 2.83, 1.73077),
        (-17.949, 0.75, None),
        (INF, d9, None),
        (-48.69, 2.69, 1.58547),  # 10
        (-21.317, 4.65, None),
        (-9.968, 1.4, 1.80133),
        (-88.559, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353507B1/embodiment-3")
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
