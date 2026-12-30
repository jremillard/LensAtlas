"""Zoom lens, 12 elements, 16.48 to 29.1 mm, f/4.67 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11

POSITIONS = {  # entrance pupil diameter, d7, d21
    1: (3.52891, 22.83725, 38.28354),
    2: (4.45269, 7.48076, 49.811043),
    3: (4.94898, 1.5827, 57.628904),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.03, 2.51696e-06, 1.97213e-09, 9.53579e-13, -4.10542e-15, 0.0),
    2: (-0.699, -5.11743e-06, 2.38317e-08, -4.7756e-10, 3.04666e-12, -4.34e-15),
}  # fmt: skip


def rows(d7, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (27.6095, 2.0, 1.744429),  # 1
        (10.4613, 13.413, None),
        (-91.8404, 2.0, 1.816),
        (20.9975, 5.0, 1.60342),
        (46.4047, 2.0, None),  # 5
        (34.9634, 4.5, 1.71736),
        (-145.3428, d7, None),
        (43.3884, 1.0, 1.788),
        (16.6939, 3.0, 1.49782),
        (-179.2154, 6.00001, None),  # 10
        (INF, 0.7, None),
        (18.7726, 3.0, 1.5168),
        (-48.4517, 5.4164, None),
        (-24.9329, 6.0, 1.755),
        (-43.6855, 2.0, None),  # 15
        (-60.8893, 1.0, 1.755),
        (18.0968, 5.0, 1.51823),
        (-17.6009, 0.1, None),
        (312.1189, 5.5, 1.49782),
        (-12.3197, 1.0, 1.83481),  # 20
        (-39.7672, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8830592B2/embodiment-2")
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
lens = build(table, epd=epd, angle=53.47)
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
