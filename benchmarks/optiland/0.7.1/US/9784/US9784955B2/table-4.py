"""Zoom lens, 10 elements, 3.11 to 29.81 mm, f/1.65 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d2, d9, d17, d19, d21
    1: (1.88485, 0.5, 52.05, 1.66, 1.46, 3.78414),
    2: (5.07463, 28.31, 11.39, 2.44, 13.52, 3.78879),
    3: (6.62444, 17.24, 1.5, 6.2, 30.73, 3.72949),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-0.642118, -1.70544e-05, 2.6457e-08, -2.14831e-10),
    12: (1.53747, 3.78429e-05, -1.04281e-08, -5.92943e-10),
    18: (5.52229, -0.000334129, -1.84867e-10, 1.71488e-07),
    19: (-17.0338, -0.000206412, 1.9352e-07, 1.9892e-07),
}  # fmt: skip


def rows(d2, d9, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (49.555, 4.37, 1.6968),  # 1
        (78.726, d2, None),
        (39.833, 1.3, 1.91082),
        (14.149, 4.33, None),
        (20.407, 0.9, 1.7725),  # 5
        (11.996, 7.06, None),
        (-55.904, 0.7, 1.83481),
        (16.432, 3.22, 1.95906),
        (64.489, d9, None),
        (INF, 1.03, None),  # 10
        (11.954, 3.67, 1.4971),
        (-38.954, 2.86, None),
        (9.341, 2.43, 1.497),
        (19.834, 0.45, 2.001),
        (8.332, 4.05, None),  # 15
        (13.395, 6.02, 1.59522),
        (-27.183, d17, None),
        (-36.005, 0.67, 1.55332),
        (47.326, d19, None),
        (INF, 1.44, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9784955B2/table-4")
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=14.3)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=6.51)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
