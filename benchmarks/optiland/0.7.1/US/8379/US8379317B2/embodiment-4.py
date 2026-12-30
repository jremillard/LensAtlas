"""Zoom lens, 10 elements, 3.4068 to 17.187 mm, f/2.0626 to 5.59286. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d6, d17, d19
    1: (1.6517, 24.101, 2.6591, 5.067475),
    2: (2.44268, 7.6281, 9.9419, 5.244166),
    3: (3.07303, 0.5008, 26.8802, 5.001935),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.81915, 0.000346941, -1.05286e-05, 1.98691e-07, -1.39198e-09),
    4: (0.0, 0.000147872, -1.59511e-05, 3.38338e-07, -3.56802e-09),
    9: (0.0, -0.000254018, -7.77061e-06, -3.05015e-07, 4.38948e-09),
    14: (0.0, 0.00553123, -0.000172108, 2.25238e-06, -1.2678e-07),
    15: (0.0, 0.00519401, -0.000140377, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (27.513, 0.4, 1.883),  # 1
        (8.818, 3.801, None),
        (62.561, 0.5, 1.854),
        (8.657, 2.659, None),
        (16.091, 3.419, 1.9858),  # 5
        (57.748, d6, None),
        (6.867, 2.404, 1.65547),
        (112.14, 0.15, None),
        (7.282, 2.17, 1.76801),
        (-12.164, 0.008, 1.56732),  # 10
        (-12.164, 0.3, 1.91084),
        (4.789, 1.571, None),
        (INF, 1.338, None),
        (-7.859, 0.4, 1.68893),
        (-11.85, 0.1, None),  # 15
        (10.506, 1.425, 1.4948),
        (-17.732, d17, None),
        (10.237, 1.5, 1.487),
        (47.865, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8379317B2/embodiment-4")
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
lens = build(table, epd=epd, angle=51.62)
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
