"""Zoom lens, 11 elements, 6.9 to 12.6 mm, f/3.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d7, d19
    1: (1.91667, 17.27, 13.752812),
    2: (2.11111, 8.36, 17.85165),
    3: (2.21053, 2.5, 22.779107),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.7308, 0.0002069, -1.1693e-06, 1.0071e-08, -6.6985e-11),
    4: (-9.0763, 0.00032203, -1.6297e-06, 1.3613e-08, 4.4349e-11),
    19: (-0.1826, 7.6664e-05, -9.8983e-08, 4.4188e-10, 3.809e-11),
}  # fmt: skip


def rows(d7, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (27.218, 1.6, 1.6935),  # 1
        (8.486, 8.88, None),
        (-85.938, 1.0, 1.77377),
        (16.755, 4.18, None),
        (34.143, 1.0, 1.49782),  # 5
        (12.785, 3.21, 1.834),
        (55.13, d7, None),
        (17.155, 1.2, 1.58144),
        (126.426, 4.23, None),
        (INF, 1.0, None),  # 10
        (14.464, 2.0, 1.49782),
        (-15.477, 0.8, 1.744),
        (32.383, 1.5, None),
        (16.21, 0.8, 1.85026),
        (9.933, 2.37, 1.5168),  # 15
        (-49.763, 5.3, None),
        (31.652, 4.0, 1.49782),
        (-10.419, 1.0, 1.77377),
        (-32.091, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9134516B2/example-4")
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
lens = build(table, epd=epd, angle=50.3)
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
