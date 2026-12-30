"""Zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16

POSITIONS = {  # entrance pupil diameter, d5, d10, d23, d29
    1: (12.5778, 1.35, 15.08, 2.0, 15.0),
    2: (23.7837, 26.25, 4.27, 4.25, 25.98),
    3: (30.2326, 33.75, 0.8, 2.1, 38.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -8.81267e-05, 6.56231e-07, 8.85959e-09, -5.44212e-11, -1.2851e-13),
    18: (0.0, 2.90566e-05, 1.12847e-06, 8.62328e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (47.892, 3.0, 1.48749),  # 1
        (194.405, 0.2, None),
        (71.819, 1.5, 1.8061),
        (32.118, 5.2, 1.48749),
        (-273.637, d5, None),  # 5
        (-117.859, 0.9, 1.72),
        (16.693, 2.7, 1.84666),
        (40.553, 2.08, None),
        (-32.797, 0.9, 1.7725),
        (321.397, d10, None),  # 10
        (21.917, 3.6, 1.66672),
        (-137.271, 1.9, None),
        (15.585, 5.0, 1.497),
        (-73.772, 0.9, 1.84666),
        (30.304, 2.9, None),  # 15
        (INF, 3.1, None),
        (89.177, 2.2, 1.58313),
        (5000.0, 3.5, None),
        (-77.256, 1.5, 1.8061),
        (-18.82, 0.6, 1.6935),  # 20
        (24.634, 3.0, None),
        (17.658, 2.8, 1.48749),
        (-34.75, d23, None),
        (289.119, 0.6, 1.6968),
        (11.213, 2.0, 1.54072),  # 25
        (29.096, 12.89, None),
        (-28.99, 3.3, 1.762),
        (-13.622, 1.0, 1.51633),
        (-63.329, d29, None),
        (INF, 1.5, 1.544),  # 30
        (INF, 1.73, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9664885B2/table-5")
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
lens = build(table, epd=epd, angle=13.57)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=5.81)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
