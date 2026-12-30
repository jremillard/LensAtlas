"""Zoom lens, 9 elements, 4.91 to 33.47 mm, f/3.4 to 5.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.35, 9.339, 5.15, 3.432),
    2: (6.966, 4.327, 11.982, 2.207),
    3: (14.8, 0.82, 15.978, 2.482),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.0012e-05, -1.2376e-08, 0.0, 0.0),
    4: (0.0, -0.00044657, 6.433e-05, -2.9023e-06, 4.3012e-08),
    5: (0.0, -0.00045914, 6.4576e-05, 2.3096e-06, -1.412e-07),
    11: (-0.5502, 0.00045447, 4.0558e-05, 6.6794e-07, 4.8575e-07),
    15: (0.0, 0.0018041, 6.3816e-05, 5.1911e-05, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.805, 0.6, 1.9229),  # 1
        (17.942, 2.3, 1.729),
        (-92.905, d3, None),
        (95.0, 0.3, 1.882),
        (5.386, 2.14, None),  # 5
        (-10.748, 0.4, 1.6968),
        (20.328, 0.2, None),
        (12.057, 1.1, 1.9459),
        (-761.091, d9, None),
        (INF, -0.42, None),  # 10
        (4.001, 1.6, 1.8344),
        (20.144, 0.85, 1.9229),
        (3.897, 0.25, None),
        (7.929, 1.0, 1.5831),
        (-13.795, d15, None),  # 15
        (15.108, 1.3, 1.5311),
        (-164.904, d17, None),
        (INF, 0.3, 1.5168),
        (INF, 1.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8780452B2/embodiment-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
