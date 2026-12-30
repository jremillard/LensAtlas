"""Zoom lens, 14 elements, 36 to 102 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d25
    1: (3.4087, 20.1182, 13.2124, 44.962006),
    2: (18.5718, 13.6283, 7.0392, 53.727721),
    3: (31.7962, 7.5055, 3.8684, 59.966818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.729e-06, -4.735e-08, 3.062e-10, -2.365e-12),
    24: (0.0, -9.195e-06, -2.412e-08, 1.272e-10, -4.185e-13),
}  # fmt: skip


def rows(d5, d12, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (142.768, 2.5, 1.86074),  # 1
        (73.483, 12.4, 1.5186),
        (-280.849, 0.1, None),
        (45.375, 9.0, 1.56384),
        (124.562, d5, None),  # 5
        (418.949, 2.0, 1.7481),
        (18.477, 5.55, None),
        (-51.766, 2.0, 1.84042),
        (76.133, 0.35, None),
        (33.856, 9.0, 1.73038),  # 10
        (-15.704, 1.7, 1.90265),
        (-443.341, d12, None),
        (126.681, 4.0, 1.4645),
        (-97.873, 0.2, None),
        (46.279, 11.0, 1.51823),  # 15
        (-26.974, 2.0, 1.86074),
        (-70.75, d17, None),
        (59.247, 6.5, 1.79631),
        (-76.39, 0.15, None),
        (30.786, 3.9, 1.56883),  # 20
        (66.406, 3.35, None),
        (-102.3, 1.85, 1.80384),
        (29.128, 4.3, None),
        (-124.935, 3.6, 1.51823),
        (-45.97, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5191476A/embodiment-1")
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
