"""Zoom lens, 7 elements, 7 to 21 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d6, d8, d13
    1: (2.5, 28.945, 0.8, 1.0, 13.640199),
    2: (4.28571, 14.886, 6.834, 9.025, 13.640158),
    3: (7.5, 6.417, 0.8, 23.528, 13.640231),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.6146e-06, 8.9973e-08, -4.1081e-10),
    13: (0.0, 0.00036158, 1.0982e-05, 5.9604e-07),
}  # fmt: skip


def rows(d3, d6, d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (158.1643, 5.4, 1.72825),  # 1
        (-18.9847, 1.354, 1.72916),
        (14.4361, d3, None),
        (23.7197, 5.0, 1.72916),
        (-20.9506, 1.0, 1.80518),  # 5
        (-2794.8349, d6, None),
        (41.554, 3.2, 1.6779),
        (-57.797, d8, None),
        (INF, 4.5548, None),
        (-4.0736, 0.8, 1.7847),  # 10
        (-7.8349, 0.5306, None),
        (-17.6719, 1.9, 1.7859),
        (-5.3395, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5157550A/embodiment-24")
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
lens = build(table, epd=epd, angle=30.7)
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
