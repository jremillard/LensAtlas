"""Zoom lens, 6 elements, 38.9 to 90.501 mm, f/4.36 to 10.13. Optiland 0.7.1.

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

POSITIONS = {  # d9, d13
    1: (10.3793, 8.589153),
    2: (5.7048, 21.386878),
    3: (1.2745, 49.60467),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (7.2295, -0.00018514, 1.5776e-07, 4.7748e-08, -6.964e-10),
    2: (0.0, -0.00020493, 5.3847e-06, -5.5169e-08, 8.309e-11),
    3: (0.0, -0.00016589, 5.3293e-06, -1.2454e-07, 8.1412e-10),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    9: (0.0, -0.00010209, 3.928e-06, -3.7759e-07, 9.6845e-09),
    10: (-32.479, -0.00012968, 6.2041e-06, -6.3178e-08, 2.505e-10),
    11: (0.0, 0.0001121, 1.2916e-06, 1.0579e-08, -1.5846e-10),
    12: (0.0, 9.0402e-05, 1.1654e-06, -8.6752e-09, 1.79e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-25.4248, 1.8, 1.57099),  # 1
        (-44.8648, 0.1, None),
        (13.3993, 4.1677, 1.497),
        (-14.6629, 0.1, None),
        (150.2542, 3.0, 1.741),  # 5
        (9.5818, 1.5, None),
        (INF, 1.4, None),
        (28.665, 4.0, 1.497),
        (-19.3307, d9, None),
        (-25.103, 2.55, 1.84666),  # 10
        (-16.178, 3.5204, None),
        (-9.8112, 1.0, 1.804),
        (-59.2098, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6717741B2/example-1")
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
