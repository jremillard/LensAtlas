"""US9939621B2/example-2: zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17
    1: (10.3, 3.56, 38.5, 18.251, 1.6, 5.176, 13.304046),
    2: (18.72, None, None, 7.166, 6.619, 7.408, 13.307484),
    3: (29.1, 5.66, 15.7, 2.405, 12.046, 10.576, 13.315595),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.841e-06, 3.023e-06, -1.926e-08, 0.0),
    4: (0.0, -3.973e-06, 3.373e-06, -2.35e-09, -2.653e-10),
    7: (0.0, -7.145e-05, -2.026e-07, 1.193e-08, 1.831e-10),
    14: (0.0, 5.024e-04, -1.733e-05, 4.606e-07, -1.011e-08),
    15: (0.0, 7.291e-04, -1.452e-05, 1.487e-07, 0.0),
    16: (0.0, 1.438e-04, 1.228e-06, -4.055e-08, 1.768e-10),
    17: (0.0, 1.467e-04, 1.368e-06, -2.735e-08, 5.125e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (78.484, 0.8, (1.603, 65.44)),  # 1
        (9.64, 3.089, None),
        (240.283, 1.0, (1.623, 58.163)),
        (14.94, 0.286, None),
        (11.133, 2.3, (2.001, 25.455)),  # 5
        (15.568, d6, None),
        (17.287, 2.475, (1.619, 63.854)),
        (-11.064, 0.8, (1.648, 33.723)),
        (-29.967, 1.5, None),
        (INF, 3.054, None),  # 10: stop
        (41.552, 2.92, (1.498, 82.57)),
        (-7.477, 0.8, (1.583, 46.422)),
        (-18.335, d13, None),
        (63.143, 0.8, (1.623, 58.163)),
        (11.5, d15, None),  # 15
        (-29.401, 2.9, (1.583, 59.46)),
        (-11.497, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/example-2")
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
    lens = build(table, focal / (f_number or 4), angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
