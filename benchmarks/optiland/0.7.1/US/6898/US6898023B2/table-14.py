"""Zoom lens, 6 elements, 3.35 to 6.44 mm, f/2.88 to 4.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d6, d15, d17
    1: (1.0, 5.7, 3.8, 1.000123),
    2: (2.977, 1.423, 6.1, 1.000166),
    3: (1.301, 0.814, 8.385, 1.000103),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.447, -0.00092475, 4.103685e-05, 2.631008e-06, -3.26838e-07),
    8: (-4.5, 0.0004864181, 6.721384e-05, -6.822639e-06, -1.395979e-06),
    13: (-11.3, -7.456721e-05, -0.000148376, -1.886347e-05, -9.735793e-07),
    14: (-66.0, -0.001716089, -0.0002455649, -1.227574e-05, -9.496339e-06),
}  # fmt: skip


def rows(d4, d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-30.895, 1.25, 1.50914),  # 1
        (3.451, 1.7, None),
        (INF, 4.7, 1.58385),
        (INF, d4, None),
        (-45.0, 1.25, 1.50914),  # 5
        (45.0, d6, None),
        (INF, 0.0, None),
        (7.694, 2.0, 1.50914),
        (-21.108, 0.3, None),
        (7.738, 2.0, 1.48749),  # 10
        (-14.932, 0.8, None),
        (-37.395, 1.5, 1.58385),
        (10.472, 0.9, None),
        (17.002, 2.0, 1.50914),
        (-59.703, d15, None),  # 15
        (INF, 1.2, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6898023B2/table-14")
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
