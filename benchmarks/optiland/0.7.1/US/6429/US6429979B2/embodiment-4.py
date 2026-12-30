"""Zoom lens, 7 elements, 29 to 112 mm, f/5.2 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d12
    1: (3.05, 11.39, 8.43523),
    2: (0.25, 3.01, 75.794335),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 3.653e-06, -1.7e-07, 0.0),
    8: (0.0, 6.172e-05, 8.952e-09, 8.233e-10),
    9: (0.0, 5.891e-05, -1.232e-07, 6.298e-09),
}  # fmt: skip


def rows(d3, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-19.417, 1.2, 1.7433),  # 1
        (48.529, 1.9, 1.65917),
        (-97.703, d3, None),
        (15.956, 4.06, 1.48749),
        (-10.901, 1.5, 1.84204),  # 5
        (-52.374, 0.88, None),
        (52.891, 2.83, 1.73077),
        (-18.318, d8, None),
        (-50.943, 2.69, 1.58547),
        (-21.717, 4.55, None),  # 10
        (-10.024, 1.4, 1.80238),
        (-87.799, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6429979B2/embodiment-4")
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
print(json.dumps(out))
