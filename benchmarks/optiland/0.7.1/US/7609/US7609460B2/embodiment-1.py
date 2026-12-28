"""US7609460B2/embodiment-1: zoom lens, 15 elements, 1 to 13.813 mm, f/1.85 to 2.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d13, d17, d32
    1: (1, 1.853, 0.263, 6.132, 1.668, 0.333, 0.245),
    2: (3.757, 2.357, 3.845, 2.55, 0.762, 1.239, 0.245),
    3: (13.813, 2.615, 5.96, 0.436, 0.99, 1.01, 0.245),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    12: (0.0, -0.00517258, -0.000274903, 0.0, 0.0),
    13: (0.0, -0.00138509, 0.000736818, -0.000217753, 0.0),
    14: (0.0, -0.0072988, 0.00209368, -0.00191226, 0.000731208),
    22: (2.754614, -0.0116739, -0.00115376, -0.000121967, 0.0),
}  # fmt: skip


def rows(d5, d10, d13, d17, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (27.0283, 0.253609, (1.84666, 23.8)),  # 1
        (7.12366, 0.948169, (1.6968, 55.5)),
        (-40.8605, 0.015134, None),
        (7.01928, 0.609747, (1.83481, 42.7)),
        (23.73248, d5, None),  # 5
        (22.75719, 0.122084, (1.83481, 42.7)),
        (2.14641, 0.493531, None),
        (-2.39061, 0.125971, (1.83481, 42.7)),
        (2.39061, 0.508593, (1.92286, 20.9)),
        (-19.82495, d10, None),  # 10
        (INF, 0.345177, None),  # 11: stop
        (4.46842, 0.74345, (1.58313, 59.5)),
        (-7.94988, d13, None),
        (5.03448, 0.38507, (1.6935, 53.2)),
        (-18.87926, 0.136065, (1.94595, 18)),  # 15
        (13.16641, 0.355275, (1.62041, 60.3)),
        (-4.9662, d17, None),
        (21.88344, 0.136536, (1.8042, 46.5)),
        (2.33565, 0.348071, None),
        (-8.59731, 0.121068, (1.6968, 55.5)),  # 20
        (7.44592, 0.87959, None),
        (3.88622, 0.724055, (1.80139, 45.5)),
        (-3.52609, 0.151713, (1.94595, 18)),
        (-7.2514, 0.458857, None),
        (8.54931, 0.387483, (1.7725, 49.6)),  # 25
        (-8.54931, 0.303048, None),
        (INF, 0.130148, (1.5168, 64.2)),
        (INF, 0.817808, None),
        (INF, 0.230029, (1.55232, 63.4)),
        (INF, 0.211869, None),  # 30
        (INF, 0.151335, (1.5168, 64.2)),
        (INF, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7609460B2/embodiment-1")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
