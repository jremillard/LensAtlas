"""Zoom lens, 8 elements, 28.81 to 80.44 mm, f/3.6 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (16.6236, 6.909, 13.307699),
    2: (8.2806, 4.5256, 25.338205),
    3: (1.2806, 2.8711, 49.491017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.4013e-06, 2.8237e-08, -3.8013e-10, 7.3182e-13),
    8: (0.0, -3.006e-05, 1.731e-08, -2.787e-09, 1.0544e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-86.5235, 1.4086, 1.79668),  # 1
        (18.5293, 3.2257, None),
        (23.108, 3.8417, 1.74),
        (62.4446, d4, None),
        (18.0979, 5.122, 1.48749),  # 5
        (-188.8233, 1.5367, None),
        (INF, 1.9208, None),
        (21.6259, 5.4332, 1.56384),
        (-22.477, 1.2806, 1.86074),
        (-67.7695, 0.6403, None),  # 10
        (INF, 3.6173, None),
        (82.0148, 1.2806, 1.84042),
        (24.1626, d13, None),
        (79.024, 4.9942, 1.6727),
        (-26.7277, 2.6359, None),  # 15
        (-12.848, 1.2806, 1.7481),
        (-81.4863, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5867325A/embodiment-9")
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
