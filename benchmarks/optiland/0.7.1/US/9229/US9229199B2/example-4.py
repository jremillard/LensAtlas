"""Zoom lens, 10 elements, 18.5 to 53.4 mm, f/4.2 to 5.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d5, d17, d19
    1: (4.40476, 34.94688, 0.42388, 17.525561),
    2: (5.95745, 17.32145, 9.1784, 17.525664),
    3: (9.03553, 0.99544, 32.58522, 17.526156),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.6195, -2.43458e-05, -1.67367e-08, -1.81369e-10, -5.31979e-13),
}  # fmt: skip


def rows(d5, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (131.6656, 1.6, 1.883),  # 1
        (16.0, 0.1, 1.49521),
        (12.4224, 7.9955, None),
        (27.3779, 3.5, 1.84666),
        (65.4766, d5, None),  # 5
        (18.6423, 3.5, 1.49782),
        (-64.7904, 0.1, None),
        (21.3192, 2.0, 1.5168),
        (30.7902, 2.0, None),
        (INF, 0.5, None),  # 10
        (16.7175, 4.0, 1.51823),
        (-18.8232, 3.0, 1.834),
        (15.1525, 6.6162, None),
        (45.0398, 5.4451, 1.49782),
        (-20.8277, 2.2, None),  # 15
        (-11.5228, 2.0, 1.5168),
        (-17.8355, d17, None),
        (-98.0, 2.0, 1.62004),
        (-100.0, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9229199B2/example-4")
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
lens = build(table, epd=epd, angle=38.99)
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
