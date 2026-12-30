"""Zoom lens, 10 elements, 42.32 to 100.285 mm, f/4.66 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17, d21
    1: (3.418, 15.977, 12.58188),
    2: (8.457, 8.12, 32.98813),
    3: (11.922, 2.5, 63.40091),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -3.0778e-06, 6.6899e-09, 2.3522e-11, -1.2635e-13),
}  # fmt: skip


def rows(d4, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (125.1043, 1.5, 1.80518),  # 1
        (47.546, 0.3, None),
        (36.131, 5.7526, 1.603),
        (-90.2949, d4, None),
        (-34.0683, 1.3, 1.8061),  # 5
        (20.9841, 0.8, None),
        (21.9772, 2.5064, 1.80518),
        (-158.647, 12.5417, None),
        (INF, 1.9126, None),
        (-49.9427, 3.1886, 1.62374),  # 10
        (-24.373, 0.1003, None),
        (27.7653, 4.0, 1.607),
        (-35.8977, 1.0889, None),
        (-17.0433, 1.9157, 1.68893),
        (27.5919, 2.335, None),  # 15
        (47.4714, 3.2857, 1.56873),
        (-16.6553, d17, None),
        (-34.4099, 3.2968, 1.80518),
        (-17.9647, 1.5001, None),
        (-16.9841, 1.6014, 1.7725),  # 20
        (96.8592, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4773744A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
