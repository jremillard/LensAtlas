"""Zoom lens, 5 elements, 6.2 to 17.5 mm, f/3 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (13.61053, 10.42386, 0.911616),
    2: (6.69822, 14.08066, 0.911391),
    3: (1.86479, 21.29803, 0.910796),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.8678, 0.00020972, 1.5784e-05, -1.4532e-06, 5.6321e-08, -5.0215e-10),
    5: (-0.5742, 0.00046644, 2.0656e-05, 1.668e-06, 9.4682e-10, 0.0),
    10: (-8.6137, 0.00090372, 6.5266e-05, 9.096e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (141.0413, 1.2, 1.8061),  # 1
        (4.8494, 2.1, None),
        (9.0059, 1.6, 1.808095),
        (21.2511, d4, None),
        (5.2425, 1.8814, 1.693501),  # 5
        (95.8418, 0.3165, None),
        (INF, 0.5165, None),
        (-13.5131, 0.8, 1.720467),
        (4.5, 2.2, 1.58913),
        (-11.9515, d10, None),  # 10
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),
        (INF, 0.5, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7599127B2/example-2")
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
