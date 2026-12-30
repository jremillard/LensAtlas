"""Endoscope objective, 6 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.4

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.014041, -0.0010308),
    11: (-2.0808, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (32.6142, 0.5692, 1.51633),  # 1
    (1.4351, 0.728, None),
    (3.5843, 0.8539, 1.72825),
    (-2.2531, 0.4269, 1.72916),
    (1.597, 0.1423, None),  # 5
    (INF, 0.0285, None),
    (7.5968, 0.4269, 1.84666),
    (2.6975, 1.1385, 1.6968),
    (-1.6051, 0.1423, None),
    (8.176, 1.7077, 1.56384),  # 10
    (-1.3632, 1.567433, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5087989A/embodiment-2")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=55.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
