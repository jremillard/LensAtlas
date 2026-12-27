"""US11269165B2/example-2: zoom lens, 12 elements, 24.72 to 116.4 mm, f/4.04 to 7.31. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d18, d20, d22, d24
    1: (24.72, 4.04, 41.8, 0.7, 27.91, 3.43, 2.51, 12.74, 0.8, 14.15),
    2: (73.51, 5.99, None, 26.43, 4.42, 1.21, 5.52, 11.96, 7.78, 27.66),
    3: (116.4, 7.31, None, 39.45, 0.8, 1.22, 5.36, 12.11, 22.31, 31.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, 3.44987e-05, -2.35349e-07, 2.95704e-09, -1.16526e-10, 8.76781e-13),
    21: (0.0, -4.51694e-05, 1.26365e-07, 1.24055e-09, -2.14786e-11, 9.63499e-14),
    22: (0.0, -5.11073e-05, 2.11344e-07, -7.26896e-10, -1.97768e-12, 1.61057e-14),
}  # fmt: skip


def rows(d3, d9, d15, d18, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.5, None),  # 1
        (56.604, 5.09, (1.59282, 68.6)),
        (300.042, d3, None),
        (132.928, 1.15, (2.0509, 26.9)),
        (18.521, 7.53, None),  # 5
        (-41.495, 0.9, (1.497, 81.5)),
        (42.419, 1.25, None),
        (36.111, 3.47, (1.92286, 20.9)),
        (670.026, d9, None),
        (27.035, 2.54, (1.85883, 30)),  # 10
        (-180.437, 1.48, None),
        (21.693, 5.85, (1.48749, 70.2)),
        (-33.77, 0.7, (2.00069, 25.5)),
        (31.881, 2.54, None),
        (INF, d15, None),  # 15: stop
        (17.291, 0.7, (1.90043, 37.4)),
        (9.388, 6.16, (1.61881, 63.9)),
        (-31.274, d18, None),
        (132.686, 0.6, (1.741, 52.6)),
        (17.363, d20, None),  # 20
        (-45.424, 1.8, (1.5311, 55.9)),
        (-6598.957, d22, None),
        (116.299, 3.5, (1.92286, 20.9)),
        (-168.312, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11269165B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
