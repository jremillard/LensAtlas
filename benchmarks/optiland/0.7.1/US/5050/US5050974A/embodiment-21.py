"""Endoscope objective, 8 elements, 1 mm, f/3.635. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.275103

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.23517, 0.1999, -0.16297, 0.043056),
    16: (-5.301, 0.0, -0.012093, 0.0066784, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3277, 1.8061),  # 1
    (0.5828, 0.7138, None),
    (-3.7267, 0.3642, 1.84666),
    (-1.2734, 0.0364, None),
    (INF, 0.1092, None),  # 5
    (-1.8059, 0.1821, 1.84666),
    (1.557, 0.6336, 1.51633),
    (-1.2178, 0.0728, None),
    (6.2187, 0.5462, 1.6968),
    (-1.8999, 0.0728, None),  # 10
    (INF, 1.0925, 1.52),
    (INF, 0.2986, None),
    (-2.2076, 0.2185, 1.84666),
    (43.3086, 0.4224, 1.51633),
    (-2.5432, 0.3038, None),  # 15
    (2.3477, 0.6191, 1.7725),
    (INF, 1.0925, 1.54814),
    (INF, 0.2913, 1.51633),
    (INF, -0.08551096, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-21")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
lens = build(ROWS, angle=56.801)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
