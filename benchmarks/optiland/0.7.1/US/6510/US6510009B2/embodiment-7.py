"""Wide-angle zoom lens for a compact camera, 7 elements, 29 to 83.2 mm, f/5.7 to 10.6. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (12.91281, 6.6402),
    2: (6.28188, 27.3654),
    3: (2.01974, 65.6456),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 9.7729e-05, -4.1226e-08, 1.0008e-08),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-17.1295, 3.3221, 1.8044),  # 1
        (92.5269, 0.3838, None),
        (139.1984, 2.3, 1.52542),
        (-269.2381, 0.7424, None),
        (64.5219, 2.2918, 1.48749),  # 5
        (-25.9828, 1.0228, None),
        (29.1531, 5.3882, 1.51633),
        (-16.1758, 1.0, None),
        (INF, d9, None),
        (498.4803, 1.3, 1.71999),  # 10
        (33.0024, 0.5, None),
        (58.386, 3.0384, 1.51742),
        (-43.6164, 4.7739, None),
        (-13.7242, 1.8, 1.71999),
        (-82.1496, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510009B2/embodiment-7")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
