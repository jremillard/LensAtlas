"""Zoom lens for a small sensor, 10 elements, 1 to 4.76775 mm, f/1.86 to 4. Optiland 0.7.1.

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

POSITIONS = {  # d6, d17, d21
    1: (5.60273, 0.33898, 0.424),
    2: (2.21683, 1.78337, 0.424),
    3: (0.33898, 5.60273, 0.424),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0049835, -7.2532e-05, 6.1279e-05),
    19: (0.0, 0.032862, -0.017713, 0.006619),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (4.4814, 0.2203, 1.755),  # 1
        (1.7086, 1.0685, None),
        (-5.4095, 0.1864, 1.48749),
        (3.1858, 0.0254, None),
        (2.8, 0.5179, 1.84666),  # 5
        (6.7296, d6, None),
        (INF, 0.1695, None),
        (6.3456, 0.4568, 1.755),
        (-5.0365, 0.1695, 1.84666),
        (-8.5438, 0.0254, None),  # 10
        (1.9093, 0.7975, 1.56384),
        (-4.4635, 1.3384, 1.801),
        (1.4288, 0.256, None),
        (10.687, 0.3775, 1.48749),
        (-5.6077, 0.0254, None),  # 15
        (2.0229, 0.4397, 1.691),
        (4.8291, d17, None),
        (2.9661, 0.4008, 1.66547),
        (18.395, 0.1525, None),
        (INF, 0.5661, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6304389B1/embodiment-1")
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
