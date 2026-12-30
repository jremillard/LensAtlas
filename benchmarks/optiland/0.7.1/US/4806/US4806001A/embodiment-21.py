"""Endoscope objective, 6 elements, 1 mm, f/3.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.330033

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.061335, -0.039851),
    12: (0.0, 0.10463, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.6068, 0.4458, 1.883),  # 1
    (1.2801, 2.0273, None),
    (3.6331, 0.7592, 1.72342),
    (-5.0124, 0.0049, None),
    (INF, 0.1026, None),  # 5
    (7.4259, 0.8539, 1.6583),
    (-1.1844, 0.3566, 1.80518),
    (-1.7581, 0.3181, None),
    (-1.2303, 0.2675, 1.84666),
    (-1.6302, 0.1337, None),  # 10
    (50.6667, 0.6241, 1.51633),
    (-2.1201, 0.8985, None),
    (INF, 0.4458, 1.51633),
    (INF, -0.079013, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4806001A/embodiment-21")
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
lens = build(ROWS, angle=70.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
