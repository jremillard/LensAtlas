"""Zoom lens, 7 elements, 39.9005 to 142.503 mm, f/5.86 to 13.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (1.6584, 14.1127, 11.326),
    2: (7.24, 6.9757, 34.5698),
    3: (16.792, 0.65, 68.4594),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (2.242, 0.00020325, 1.6085e-06, -5.5776e-09, 4.9353e-10),
    10: (4.3324, 6.1457e-05, 2.9353e-06, -6.5818e-08, 4.6523e-10),
    11: (6.0, 4.3238e-06, 3.4855e-06, -6.6017e-08, 3.2782e-10),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (23.9451, 3.15, 1.497),  # 1
        (-72.427, 0.8, 1.79504),
        (-264.0005, d3, None),
        (-15.6751, 1.2, 1.83481),
        (75.627, 3.9, 1.6727),  # 5
        (-101.0923, 1.0, None),
        (INF, 0.95, None),
        (22.4174, 2.1, 1.5145),
        (-13.8917, d9, None),
        (-52.6837, 2.2, 1.68893),  # 10
        (-26.24, 3.8, None),
        (-9.2997, 1.0, 1.755),
        (-46.8296, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577452B2/embodiment-3")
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
