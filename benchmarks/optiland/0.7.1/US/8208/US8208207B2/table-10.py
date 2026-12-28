"""US8208207B2/table-10: zoom lens, 6 elements, 4.217 to 20.56 mm, f/3.6 to 5.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.217, 3.6, 49.5, 13.68, 2.851, 2.424),
    2: (9.0, 5.283, 24.5, 5.373, 7.6, 2.535),
    3: (20.56, 5.95, 11.2, 1.48, 19.574, 1.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.707e-04, -1.525e-05, 1.248e-08, 2.667e-09, 0.0),
    2: (0.0, -4.634e-04, -2.122e-05, 5.968e-06, -3.274e-07, 0.0),
    3: (0.0, -1.355e-03, -4.641e-05, 8.01e-06, -2.566e-07, 0.0),
    4: (0.0, -1.194e-03, -3.615e-05, 5.956e-06, -2.016e-07, 0.0),
    6: (0.0, -6.73e-04, -2.225e-04, 8.251e-06, 0.0, 0.0),
    7: (0.0, -1.562e-03, 1.088e-04, 0.0, 0.0, 0.0),
    8: (0.0, -2.957e-03, 1.223e-04, 9.61e-06, 0.0, 0.0),
    11: (0.0, 6.515e-04, -1.064e-04, 5.198e-06, -2.419e-07, 5.056e-09),
    12: (0.0, 1.279e-03, -1.416e-04, 5.339e-06, -1.463e-07, 2.063e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (600.0, 0.65, (1.75501, 51.2)),  # 1
        (4.806, 1.485, None),
        (6.75, 1.428, (1.82115, 24.1)),
        (11.216, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.513, 1.646, (1.59201, 67)),
        (-15.784, 0.07, None),
        (3.881, 1.031, (1.58313, 59.5)),
        (7.454, 0.5, (2.001, 29.1)),
        (2.817, d10, None),  # 10
        (221.402, 1.436, (1.54358, 55.7)),
        (-10.303, d12, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.51, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, 0.589993, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208207B2/table-10")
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
