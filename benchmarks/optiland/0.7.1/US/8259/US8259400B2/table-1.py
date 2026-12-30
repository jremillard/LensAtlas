"""Zoom lens, 12 elements, 16.5 to 53.3 mm, f/3.5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d7, d12, d16, d21
    1: (4.71429, 31.23, 1.61, 15.53, 38.292609),
    2: (6.83333, 9.55, 7.22, 9.92, 57.782185),
    3: (8.88333, 2.07, 11.15, 5.99, 84.336386),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.5491e-05, 5.9408e-08, -1.065e-10, 7.2775e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (33.333, 1.9, 1.795),  # 1
        (16.1, 0.17, 1.55389),
        (13.6, 10.6, None),
        (-102.031, 1.5, 1.72916),
        (27.621, 2.3, None),  # 5
        (28.541, 3.45, 1.84666),
        (82.554, d7, None),
        (27.3, 0.9, 1.80518),
        (15.551, 4.6, 1.51823),
        (-37.422, 0.1, None),  # 10
        (25.246, 2.45, 1.51823),
        (55.309, d12, None),
        (INF, 2.9, None),
        (-32.302, 2.75, 1.85026),
        (-11.682, 0.8, 1.7725),  # 15
        (161.664, d16, None),
        (INF, 3.0, 1.51823),
        (-23.681, 0.1, None),
        (114.651, 5.0, 1.49782),
        (-16.345, 1.0, 1.85026),  # 20
        (-46.453, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8259400B2/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=42.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
