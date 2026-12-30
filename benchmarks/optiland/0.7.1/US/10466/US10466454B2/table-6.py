"""Zoom lens, 11 elements, 18.741 to 52.082 mm, f/3.77 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d21
    1: (4.68539, 1.546, 13.592, 3.099, 18.020688),
    2: (8.62389, 11.351, 5.482, 3.099, 29.171334),
    3: (13.0205, 25.19, 2.5, 3.099, 35.05255),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.2661e-06, -3.6941e-08, 1.1775e-10, -9.9812e-14),
    21: (0.0, 2.9052e-05, -1.1997e-08, -6.9828e-10, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (53.5681, 1.6, 1.84666),  # 1
        (37.0346, 5.7211, 1.6968),
        (353.3821, d3, None),
        (45.0, 1.2492, 1.804),
        (12.0, 4.6255, None),  # 5
        (-419.8499, 1.0, 1.804),
        (16.0327, 2.2223, None),
        (17.7685, 3.0523, 1.84666),
        (54.0639, d9, None),
        (30.8461, 2.0203, 1.6968),  # 10
        (1697.1702, d11, None),
        (INF, 0.5, None),
        (15.5855, 3.7128, 1.5168),
        (-13.3636, 1.0121, 1.7552),
        (-31.5468, 4.5348, None),  # 15
        (52.8796, 1.0, 1.95),
        (26.1372, 4.8969, None),
        (23.6866, 2.7133, 1.54072),
        (-63.5925, 1.9047, None),
        (-10.9032, 1.5, 1.804),  # 20
        (-19.7349, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10466454B2/table-6")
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
lens = build(table, epd=epd, angle=39.16)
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
