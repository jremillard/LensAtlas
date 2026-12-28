"""US10802249B2/embodiment-1: zoom lens, 12 elements, 24.71 to 67.99 mm, f/4.12. Optiland 0.7.1.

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
    1: (24.71, 4.12, 41.2, 0.7, 23.13, 2.33, 3.65, 1.99, 11.67, 11.49),
    2: (39.34, 4.12, 28.81, 11.1, 10.84, 3.41, 2.57, 2.08, 11.58, 21.44),
    3: (67.99, 4.12, 17.65, 24.09, 2.0, 4.99, 0.99, 1.2, 12.47, 39.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.39681e-05, -9.946e-09, -4.32812e-10, 2.18825e-12),
    11: (0.0, 4.258e-05, -1.32388e-07, 4.29502e-10, 2.79238e-13),
    15: (0.0, 2.56431e-05, 1.30909e-07, -1.51007e-09, 7.72682e-12),
    22: (0.0, -8.00112e-06, -7.13984e-09, 2.00109e-11, -2.96168e-13),
}  # fmt: skip


def rows(d2, d8, d13, d15, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (59.366, 4.85, (1.72916, 54.7)),  # 1
        (264.531, d2, None),
        (81.694, 1.4, (1.90043, 37.4)),
        (16.034, 8.92, None),
        (-102.984, 1.0, (1.59522, 67.7)),  # 5
        (37.985, 0.5, None),
        (31.566, 3.89, (2.00069, 25.5)),
        (136.147, d8, None),
        (INF, 1.0, None),  # 9: stop
        (16.022, 6.42, (1.58313, 59.5)),  # 10
        (-32.008, 0.81, None),
        (-64.027, 0.8, (1.53172, 48.8)),
        (14.474, d13, None),
        (23.234, 4.16, (1.4971, 81.6)),
        (-31.33, d15, None),  # 15
        (-70.257, 4.36, (1.6935, 53.2)),
        (-12.679, 1.0, (2.00069, 25.5)),
        (-20.377, d18, None),
        (59.904, 0.8, (1.95375, 32.3)),
        (18.402, d20, None),  # 20
        (-19.606, 1.6, (1.58313, 59.4)),
        (-60.776, 0.15, None),
        (-838.394, 5.02, (1.92286, 20.9)),
        (-41.738, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10802249B2/embodiment-1")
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
