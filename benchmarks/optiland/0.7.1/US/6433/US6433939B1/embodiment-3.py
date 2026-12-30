"""Zoom lens, 9 elements, 29 to 115 mm, f/3.8 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (2.29, 12.99, 8.283446),
    2: (9.57, 7.09, 26.666481),
    3: (21.65, 2.09, 78.840189),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.762e-05, -7.034e-08, 1.383e-09),
    13: (0.0, 5.74e-05, -4.367e-08, 3.292e-09),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-65.341, 1.5, 1.846),  # 1
        (-131.137, 0.1, None),
        (216.503, 2.4, 1.6),
        (-57.771, d4, None),
        (-18.868, 1.6, 1.83481),  # 5
        (13.015, 4.88, 1.80168),
        (-99.32, 0.35, None),
        (19.929, 4.13, 1.48749),
        (-11.188, 2.0, 1.84666),
        (-59.256, 1.18, None),  # 10
        (51.75, 2.83, 1.73077),
        (-16.95, d12, None),
        (-69.112, 2.83, 1.58547),
        (-25.019, 3.99, None),
        (-10.896, 1.4, 1.69),  # 15
        (185.421, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433939B1/embodiment-3")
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
