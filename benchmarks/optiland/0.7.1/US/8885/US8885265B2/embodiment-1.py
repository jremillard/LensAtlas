"""US8885265B2/embodiment-1: zoom lens, 6 elements, 5.212 to 19.242 mm, f/3.1 to 6.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.2121, 3.10079, 37.3626, 11.2628, 3.7133, 3.524, 0.447316),
    2: (10.0233, 4.40642, None, 4.4076, 9.1502, 2.907, 0.448255),
    3: (19.2423, 6.7652, None, 0.5, 17.9895, 3.0106, 0.458789),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.08832e-04, -2.04287e-05, 9.45315e-07, 2.92829e-08, 1.80889e-09),
    4: (0.0, -3.86726e-04, -4.66391e-05, 2.73304e-06, -4.91257e-08, 1.43241e-09),
    8: (0.0, -9.68901e-04, -2.58799e-04, 5.07983e-06, -9.85068e-07, -6.21132e-07),
    10: (0.0, 7.08354e-04, -4.50523e-04, 4.09177e-05, -2.95424e-05, -9.80954e-13),
    11: (0.0, -2.0589e-04, -2.26415e-05, 1.22697e-05, -9.09644e-07, 2.05933e-08),
    12: (0.0, 5.47111e-04, -1.60423e-04, 2.59961e-05, -1.52383e-06, 3.06319e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-62.8644, 0.3, (1.62041, 60.3)),  # 1
        (4.9846, 1.7177, None),
        (10.9505, 1.4029, (1.6069, 27)),
        (37.7596, d4, None),
        (INF, -0.2, None),  # 5: stop
        (5.1576, 1.6884, (1.497, 81.6)),
        (-20.6787, 0.2, None),
        (3.7722, 1.0522, (1.52996, 55.8)),
        (7.1642, 0.6, (1.6069, 27)),
        (2.7628, d10, None),  # 10
        (130.6604, 1.5786, (1.52996, 55.8)),
        (-11.2098, d12, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8885265B2/embodiment-1")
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
