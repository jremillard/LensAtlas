"""Camera lens, 10 elements, 35.863 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d5, d9, d18
    1: (3.5863, 7.35193, 7.8648, 38.02972),
    2: (3.57578, 6.26188, 7.64679, 39.33778),
    3: (3.52656, 1.08512, 6.61144, 45.54988),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (372.9935, -1.039e-05, -5.4216e-09, 3.2047e-11),
}  # fmt: skip


def rows(d5, d9, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (368.3548, 2.0, 1.804),  # 1
        (37.5033, 10.2832, None),
        (-451.8992, 15.85, 1.5168),
        (43.7784, 9.5, 1.816),
        (-104.9084, d5, None),  # 5
        (INF, 0.0, None),
        (43.9953, 10.3, 1.882997),
        (-57.8881, 2.0, 1.71736),
        (68.4103, d9, None),
        (INF, 6.0, None),  # 10
        (-29.9403, 3.0, 1.772499),
        (-25.3086, 2.3, 1.80518),
        (140.946, 2.0, None),
        (-303.1323, 2.5, 1.7433),
        (-1000.0, 4.0, 1.7481),  # 15
        (-55.7918, 0.1, None),
        (283.4488, 7.5, 1.7481),
        (-31.6703, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7663816B2/example-2")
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
lens = build(table, epd=epd, angle=31.63)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
