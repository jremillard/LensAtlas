"""US12625353B2/example-7: zoom lens, 11 elements, 20.6 to 48.5 mm, f/4.1 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (20.6, 4.1, 46.39, 26.05, 1.0, 2.72),
    2: (31.11, 5.2, None, 13.88, 2.05, 13.84),
    3: (48.5, 5.88, None, 1.7, 6.67, 21.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -2.18376e-04, 8.06571e-07, -7.88304e-09),
    19: (0.0, -1.88281e-04, 7.884e-07, -4.74781e-09),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (42.299, 1.5, (1.755, 52.3)),  # 1
        (18.914, 8.16, None),
        (-142.144, 1.2, (1.59282, 68.6)),
        (30.217, 5.54, None),
        (33.034, 2.03, (1.963, 24.1)),  # 5
        (50.217, d6, None),
        (3588.151, 3.04, (1.53775, 74.7)),
        (-40.853, 1.62, None),
        (23.007, 4.07, (1.79952, 42.2)),
        (-26.519, 1.01, (1.95375, 32.3)),  # 10
        (79.436, 3.46, None),
        (INF, 5.69, None),  # 12: stop
        (28.102, 1.0, (1.8515, 40.8)),
        (11.348, 4.25, (1.59522, 67.7)),
        (-45.381, d15, None),  # 15
        (41.052, 0.8, (1.51742, 52.4)),
        (15.294, 6.27, None),
        (-51.838, 2.1, (1.5311, 55.9)),
        (-1006.304, d19, None),
        (-200.0, 5.59, (1.7725, 49.6)),  # 20
        (-45.565, 19.41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12625353B2/example-7")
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
