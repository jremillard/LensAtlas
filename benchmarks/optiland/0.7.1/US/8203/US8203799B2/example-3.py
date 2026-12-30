"""Zoom lens, 8 elements, 5.98 to 17.298 mm, f/2.96 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8

POSITIONS = {  # entrance pupil diameter, d4, d10, d12
    1: (2.01802, 8.47397, 0.80166, 5.38367),
    2: (2.40217, 4.20275, 7.59953, 3.00315),
    3: (2.89754, 0.38726, 13.53954, 1.19075),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.001374, -7.1504e-06, 2.6514e-08),
    2: (0.0, 0.00029661, -2.4559e-05, 2.8487e-07),
    4: (0.0, 0.00089788, 1.9516e-05, 9.0737e-07),
    5: (-1.9133, 0.013419, -0.0010578, 0.0003699),
    7: (0.0, -0.00079343, -0.0025815, 0.0012054),
    9: (-0.5997, -0.0024657, -0.0012729, 0.00042326),
    12: (-0.9686, 0.0012715, 0.0, 0.0),
    13: (0.0, 0.0020349, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-9.3125, 0.8, 1.53071),  # 1
        (-81.6191, 0.8, 1.63387),
        (-13.3905, 0.8, 1.53071),
        (39.3694, d4, None),
        (2.5006, 1.1, 1.53071),  # 5
        (4.5492, 0.15, 1.63387),
        (2.5784, 0.7, None),
        (INF, 0.1, None),
        (4.9712, 1.0, 1.53071),
        (102.653, d10, None),  # 10
        (-8.5328, 1.2, 1.53071),
        (-4.3793, d12, None),
        (-6.6156, 0.6, 1.53071),
        (2110.9385, 0.3, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.33456, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8203799B2/example-3")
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
lens = build(table, epd=epd, angle=34.8)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=20.5)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=12.4)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
