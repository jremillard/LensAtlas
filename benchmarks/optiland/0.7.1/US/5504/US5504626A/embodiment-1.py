"""Zoom lens, 13 elements, 28.8 to 106 mm, f/4.6 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d13, d19, d25
    1: (12.6861, 33.6506, 1.5, 13.0293, 38.201111),
    2: (10.668, 6.9961, 6.6764, 7.839, 51.617216),
    3: (1.3, 2.3777, 10.151, 1.5, 83.299491),
}

ASPHERES = {  # surface: K, A4, A6, A8
    24: (0.0, -9.7947e-06, -1.081e-08, 1.1514e-10),
}  # fmt: skip


def rows(d6, d8, d13, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (108.7323, 1.98, 1.7859),  # 1
        (25.6832, 7.053, None),
        (-262.511, 1.738, 1.72916),
        (50.6163, 0.15, None),
        (36.3305, 4.463, 1.84666),  # 5
        (128.9026, d6, None),
        (41.5099, 2.0, 1.48749),
        (34.7527, d8, None),
        (51.6592, 1.5, 1.84666),
        (21.5382, 6.318, 1.72916),  # 10
        (-102.5377, 0.15, None),
        (27.069, 4.857, 1.48749),
        (-255.0295, d13, None),
        (INF, 1.745, None),
        (-579.1368, 3.469, 1.78472),  # 15
        (-19.8029, 1.5, 1.7859),
        (57.025, 1.158, None),
        (-88.3583, 1.485, 1.7859),
        (108.8552, d19, None),
        (68.6007, 3.679, 1.6968),  # 20
        (-42.3806, 0.15, None),
        (35.3336, 4.749, 1.55232),
        (-39.8426, 0.059, None),
        (-38.6416, 1.8, 1.8044),
        (32.1582, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504626A/embodiment-1")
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
