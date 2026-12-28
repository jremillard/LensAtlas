"""US10802249B2/embodiment-3: zoom lens, 12 elements, 24.71 to 67.99 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d2, d8, d13, d15, d18, d20, d24
    1: (24.71, 4.12, 41.21, 0.7, 20.61, 2.2, 3.26, 3.1, 12.99, 7.69),
    2: (39.2, 4.12, 28.89, 10.68, 9.64, 3.24, 2.23, 2.89, 13.2, 17.6),
    3: (67.99, 4.12, 17.65, 23.47, 2.0, 4.47, 0.99, 1.19, 14.89, 35.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.68203e-05, -7.09048e-10, -7.56893e-10, 5.08527e-12),
    11: (0.0, 4.89251e-05, -1.42739e-07, 2.54589e-10, 3.45598e-12),
    15: (0.0, 2.6e-05, 1.52119e-07, -1.4025e-09, 6.25646e-12),
    21: (0.0, 1.33765e-05, -9.58993e-09, 4.94112e-11, 2.79758e-13),
    22: (0.0, 7.54582e-07, -2.62611e-08, 6.76732e-11, -1.38692e-13),
}  # fmt: skip


def rows(d2, d8, d13, d15, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (58.432, 4.48, (1.804, 46.6)),  # 1
        (217.515, d2, None),
        (71.008, 1.3, (1.90043, 37.4)),
        (15.359, 9.94, None),
        (-178.801, 1.0, (1.497, 81.5)),  # 5
        (33.045, 0.49, None),
        (27.565, 2.64, (2.00069, 25.5)),
        (60.146, d8, None),
        (INF, 0.3, None),  # 9: stop
        (15.202, 6.48, (1.58313, 59.5)),  # 10
        (-31.166, 0.72, None),
        (-77.075, 0.8, (1.6228, 57)),
        (14.758, d13, None),
        (22.925, 4.38, (1.4971, 81.6)),
        (-31.451, d15, None),  # 15
        (-73.189, 4.5, (1.72916, 54.7)),
        (-12.078, 1.0, (2.00069, 25.5)),
        (-20.348, d18, None),
        (42.266, 0.8, (2.001, 29.1)),
        (18.398, d20, None),  # 20
        (-19.095, 1.5, (1.58313, 59.5)),
        (-232.858, 0.15, None),
        (-1348.178, 6.23, (1.92286, 20.9)),
        (-36.044, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10802249B2/embodiment-3")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
