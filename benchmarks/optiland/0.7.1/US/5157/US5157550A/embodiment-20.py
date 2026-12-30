"""Zoom lens, 9 elements, 7 to 21 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d8, d11, d16
    1: (2.5, 31.06, 0.6, 1.0, 14.853664),
    2: (4.28571, 12.586, 11.469, 8.606, 14.85336),
    3: (7.5, 2.4, 8.654, 21.605, 14.853919),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -8.2839e-06, -6.4078e-09),
    16: (0.0, 0.00024487, 4.1822e-06),
}  # fmt: skip


def rows(d5, d8, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (44.566, 1.2, 1.72916),  # 1
        (21.0144, 1.9, None),
        (52.6896, 5.0, 1.80518),
        (-26.9346, 1.2, 1.7725),
        (18.3715, d5, None),  # 5
        (30.3953, 3.8, 1.72916),
        (-39.8855, 1.0, 1.80518),
        (294.7054, d8, None),
        (31.1464, 5.2, 1.72916),
        (-18.5539, 1.0, 1.80518),  # 10
        (-41.5452, d11, None),
        (INF, 1.8, None),
        (-6.1842, 1.0, 1.72342),
        (-13.3193, 0.2, None),
        (-28.379, 2.8, 1.72916),  # 15
        (-7.0616, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5157550A/embodiment-20")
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=30.95)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
