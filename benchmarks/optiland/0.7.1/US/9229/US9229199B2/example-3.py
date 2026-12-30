"""Zoom lens, 10 elements, 18.5 to 53.4 mm, f/4.09 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d5, d18
    1: (4.52323, 34.93211, 17.969837),
    2: (6.74699, 17.33034, 26.873721),
    3: (9.11263, 1.02623, 50.679888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.5374, -2.54727e-05, 2.5379e-08, -3.22292e-10, 1.25143e-13),
}  # fmt: skip


def rows(d5, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (192.4821, 1.6, 1.883),  # 1
        (17.0, 0.05, 1.49521),
        (14.012, 8.4428, None),
        (30.3318, 3.5, 1.80809),
        (72.5178, d5, None),  # 5
        (17.8809, 3.5, 1.5168),
        (-94.2081, 0.1, None),
        (19.8773, 2.0, 1.5168),
        (30.3413, 2.0, None),
        (INF, 0.5, None),  # 10
        (17.2606, 4.0, 1.51823),
        (-18.9993, 3.0, 1.834),
        (13.4646, 3.6127, None),
        (29.2549, 8.6302, 1.49782),
        (-19.8743, 2.0, 1.7725),  # 15
        (-24.7511, 2.5, None),
        (-10.9147, 2.0, 1.5168),
        (-14.0274, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9229199B2/example-3")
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
lens = build(table, epd=epd, angle=40.0)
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
