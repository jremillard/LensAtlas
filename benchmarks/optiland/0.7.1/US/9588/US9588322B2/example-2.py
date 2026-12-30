"""Zoom lens, 7 elements, 5.25 to 24.91 mm, f/1.86 to 5.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d13, d15
    1: (2.82258, 19.0919, 5.0278, 2.9729),
    2: (3.31909, 7.0988, 13.9771, 2.3943),
    3: (4.21489, 1.63, 31.0494, 2.1507),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7888, 6.53608e-05, 1.34649e-06, -4.84488e-08, 3.84951e-10),
    3: (0.0, -4.00525e-05, -1.0744e-07, -2.66215e-09, 0.0),
    4: (0.0, -6.04984e-05, 0.0, 0.0, 0.0),
    6: (-0.5848, 0.0, -8.34308e-08, 0.0, 0.0),
    7: (0.0, 4.49491e-05, -4.78705e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-3585.4492, 0.8, 1.80139),  # 1
        (6.4743, 3.8654, None),
        (13.7378, 1.55, 2.1478),
        (20.31, d4, None),
        (INF, 0.35, None),  # 5
        (7.9337, 2.55, 1.72903),
        (-116.7893, 0.1, None),
        (9.802, 2.6, 1.7725),
        (-24.6683, 0.6, 2.001),
        (5.3431, 1.0513, None),  # 10
        (20.0937, 1.9, 1.65844),
        (-27.3694, 0.3, None),
        (INF, d13, None),
        (24.8104, 2.0, 1.618),
        (-38.0505, d15, None),  # 15
        (INF, 0.4, 1.5168),
        (INF, 0.3, None),
        (INF, 0.5, 1.5168),
        (INF, 0.53, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9588322B2/example-2")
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
lens = build(table, epd=epd, angle=44.975)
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
