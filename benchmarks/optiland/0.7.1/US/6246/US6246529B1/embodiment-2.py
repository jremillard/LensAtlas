"""Zoom lens, 12 elements, 20.6 to 34 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11, d23
    1: (15.704, 7.823, 36.89797),
    2: (1.2, 2.892, 54.053712),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.128e-06, -2.723e-08, -1.768e-11),
}  # fmt: skip


def rows(d7, d11, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (49.958, 1.5, 1.7725),  # 1
        (18.055, 7.133, None),
        (77.021, 1.5, 1.804),
        (23.434, 0.28, 1.53256),
        (18.523, 9.645, None),  # 5
        (37.751, 3.237, 1.84666),
        (85.635, d7, None),
        (44.844, 5.556, 1.51742),
        (-24.795, 0.912, None),
        (-23.374, 1.5, 1.8061),  # 10
        (-57.231, d11, None),
        (INF, 0.9, None),
        (40.468, 7.0, 1.57099),
        (-47.043, 0.1, None),
        (26.971, 4.522, 1.48749),  # 15
        (-26.971, 1.5, 1.83481),
        (52.869, 5.053, None),
        (58.927, 2.0, 1.84666),
        (23.385, 1.307, None),
        (-377.425, 2.467, 1.6516),  # 20
        (-29.833, 0.1, None),
        (-66.632, 1.868, 1.6516),
        (-42.526, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6246529B1/embodiment-2")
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
