"""Zoom lens, 6 elements, 36 to 77.6 mm, f/4.1 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (24.2859, 45.29822),
    2: (12.12124, 55.645997),
    3: (0.99581, 76.04566),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.7527e-06, 2.1368e-08, -1.9016e-10, 2.0545e-13),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (100.0055, 1.8, 1.772789),  # 1
        (18.3572, 6.7333, None),
        (22.9642, 2.1, 1.860741),
        (31.0612, d4, None),
        (26.6262, 3.1, 1.58913),  # 5
        (-77.2457, 1.3, None),
        (18.3947, 5.2, 1.5168),
        (150.8155, 0.75, None),
        (-54.8703, 3.4, 1.7552),
        (16.9453, 2.1, None),  # 10
        (-403.5986, 2.45, 1.68893),
        (-26.759, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5452134A/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
