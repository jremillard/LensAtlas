"""Zoom lens for a small sensor, 10 elements, 1 to 4.76779 mm, f/1.97 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d18, d22
    1: (5.68836, 0.33898, 0.424),
    2: (2.24738, 1.80687, 0.424),
    3: (0.33899, 5.68835, 0.424),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00562654, -0.000226951, 7.18615e-05),
    19: (0.0, 0.0309998, -0.0120857, 0.00253168),
}  # fmt: skip


def rows(d6, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (4.5213, 0.2203, 1.755),  # 1
        (1.693, 1.0212, None),
        (-5.1258, 0.1864, 1.56384),
        (3.6093, 0.0254, None),
        (3.0746, 0.5285, 1.84666),  # 5
        (11.3974, d6, None),
        (INF, 0.1695, None),
        (9.1185, 0.3782, 1.755),
        (-10.4597, 0.0254, None),
        (2.7302, 0.3876, 1.757),  # 10
        (5.2755, 0.0254, None),
        (2.7963, 0.5268, 1.56883),
        (-9.2484, 1.3584, 1.84666),
        (1.5499, 0.3615, None),
        (-36.649, 0.338, 1.51633),  # 15
        (-5.4324, 0.0254, None),
        (2.497, 0.4117, 1.801),
        (7.4341, d18, None),
        (2.9661, 0.3999, 1.66547),
        (17.6272, 0.1525, None),  # 20
        (INF, 0.5661, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6304389B1/embodiment-2")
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
