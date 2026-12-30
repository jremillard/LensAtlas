"""Zoom lens, 3 elements, 1.77 to 4.36 mm, f/2.86 to 4.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.089  # no value depends on it

POSITIONS = {  # d2, d4, d6, d10
    1: (4.685, 0.447, 0.787, 0.431097),
    2: (3.239, 0.451, 1.276, 0.431097),
    3: (1.4, 0.59, 2.097, 0.431097),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0179138, -0.00866436, 0.00144295, -5.78286e-05),
    2: (0.0, 0.0230304, -0.0123879, -0.00754553, 0.00152176),
    3: (-0.192438, -0.0452768, -0.059638, 0.0453506, -0.137558),
    4: (-0.63841, 0.0236462, -0.0690051, -0.0670726, 0.0332103),
    5: (0.0, 0.177263, -0.158128, -0.344872, 0.578867),
    6: (0.0, 0.284342, -0.140979, 0.229327, -0.0579137),
}  # fmt: skip


def rows(d2, d4, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (11.076, 0.45, 1.5247),  # 1
        (1.573, d2, None),
        (1.41, 0.95, 1.5247),
        (-1.915, d4, None),
        (-2.327, 0.4, 1.607),  # 5
        (4.631, d6, None),
        (INF, 0.55, 1.517),
        (INF, 0.4, None),
        (INF, 0.4, 1.517),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7072121B2/embodiment-4")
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
