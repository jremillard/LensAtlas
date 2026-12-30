"""Zoom lens, 15 elements, 28.97 to 290.485 mm, f/4.85 to 7.3. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d20, d30
    1: (0.901, 24.865, 19.384, 38.408852),
    2: (21.302, 10.746, 8.043, 76.469022),
    3: (37.559, 1.3, 0.9, 128.498109),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -5.8932e-06, -2.4765e-08, 1.5369e-10, -1.4483e-12),
    29: (0.0, -1.3795e-05, -1.8049e-08, 1.286e-10, -4.9007e-13),
}  # fmt: skip


def rows(d5, d13, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (91.595, 2.8, 1.84666),  # 1
        (57.69, 7.682, 1.48749),
        (-580.651, 0.1, None),
        (43.579, 6.0, 1.48749),
        (160.596, d5, None),  # 5
        (424.713, 1.65, 1.816),
        (17.026, 5.05, None),
        (-50.556, 1.3, 1.7725),
        (87.065, 0.1, None),
        (38.226, 3.7, 1.84666),  # 10
        (-41.611, 1.25, None),
        (-28.094, 1.289, 1.741),
        (127.887, d13, None),
        (INF, 0.65, None),
        (41.599, 4.0, 1.497),  # 15
        (-50.428, 0.12, None),
        (47.764, 3.8, 1.48749),
        (-279.212, 2.212, None),
        (-40.224, 1.25, 1.84666),
        (-135.1, d20, None),  # 20
        (39.86, 4.7, 1.497),
        (-201.712, 3.277, None),
        (195.178, 1.65, 1.7725),
        (58.552, 1.0, None),
        (59.822, 3.7, 1.51823),  # 25
        (-664.625, 0.15, None),
        (39.594, 4.4, 1.54814),
        (-184.22, 4.288, None),
        (-119.534, 1.5, 1.83481),
        (55.043, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6324018B1/embodiment-7")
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
