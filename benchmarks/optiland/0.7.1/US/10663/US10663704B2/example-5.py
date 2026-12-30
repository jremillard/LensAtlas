"""Zoom lens, 12 elements, 18.5 to 53.29 mm, f/3.27 to 4.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d22
    1: (5.65749, 0.2, 2.68588, 13.05009, 19.363077),
    2: (7.07311, 0.53995, 2.97437, 4.25341, 32.551371),
    3: (11.4602, 18.55691, 4.4869, 0.2, 38.063892),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -3.13683e-05, -3.13787e-08, -1.62732e-09, 3.6935e-12),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (43.6089, 0.8, 1.846663),  # 1
        (26.7076, 8.7676, 1.804199),
        (168.7089, d3, None),
        (60.1788, 0.8, 1.903658),
        (13.1274, 6.8449, None),  # 5
        (-40.4915, 0.8, 1.739905),
        (22.2763, 0.2, None),
        (20.5255, 3.7229, 1.92286),
        (-63.7521, d9, None),
        (-21.857, 0.8, 1.806099),  # 10
        (-58.888, d11, None),
        (2824.2386, 1.3308, 1.804199),
        (-46.2898, 0.2, None),
        (19.5419, 2.8008, 1.785897),
        (-21.4622, 0.8, 1.846663),  # 15
        (88.8419, 1.0643, None),
        (INF, 13.9355, None),
        (-164.5357, 5.8435, 1.487496),
        (-10.4013, 0.8, 1.7589),
        (-44.2438, 0.2, None),  # 20
        (42.0115, 2.6551, 1.890489),
        (-765.8628, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10663704B2/example-5")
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
lens = build(table, epd=epd, angle=41.98)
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
