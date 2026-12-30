"""Zoom lens, 8 elements, 28.8 to 68 mm, f/3.44 to 4.57. Optiland 0.7.1.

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

POSITIONS = {  # d8, d18, d19
    1: (40.647, -0.21, 41.1),
    2: (11.428, 8.8, 48.588),
    3: (0.921, 11.8, 59.596),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 7.869e-06, 5.53e-09, 1.571e-11, 5.093e-14),
}  # fmt: skip


def rows(d8, d18, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 0.7, None),
        (166.62, 1.8, 1.77279),
        (22.658, 5.8, None),
        (66.081, 2.0, 1.50137),  # 5
        (27.945, 4.1, None),
        (33.728, 5.4, 1.68893),
        (167.208, d8, None),
        (INF, 0.75, None),
        (42.441, 4.0, 1.48749),  # 10
        (-102.151, 0.1, None),
        (45.311, 3.1, 1.48749),
        (169.942, 1.0, None),
        (18.696, 5.5, 1.4645),
        (-78.099, 7.1, 1.80384),  # 15
        (16.734, 2.6, None),
        (284.772, 3.0, 1.56732),
        (-33.969, d18, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5559635A/table-2")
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
