"""US12574644B2/example-3: zoom lens, 16 elements, 24.72 to 62.74 mm, f/4.42 to 4.46. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d14, d22, d26, d30
    1: (24.72, 4.42, 39.38, 1.49, 11.38, 8.45, 2.88, 7.08, 20.67),
    2: (38.44, 4.01, 29.355, 17.28, 5.61, 5.37, 3.0, 9.0, 29.03),
    3: (62.74, 4.46, 19.02, 35.13, 1.92, 3.28, 2.68, 8.9, 46.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.02235e-06, -1.26698e-07, 3.27566e-10, -6.57437e-13, 3.59543e-15),
    7: (0.0, -1.03112e-05, -1.74132e-07, 9.54366e-10, -6.45069e-12, 2.82181e-14),
    13: (0.0, 4.18805e-06, 5.78188e-08, -4.30261e-10, 3.52438e-12, 0.0),
    14: (0.0, 1.45249e-05, 1.01004e-07, -7.06082e-10, 4.89981e-12, 0.0),
    21: (0.0, -2.15711e-05, 3.3796e-08, 1.30507e-10, -2.86132e-12, 1.50502e-14),
    22: (0.0, 3.13199e-05, 3.43701e-08, -1.37924e-10, -1.52635e-12, 1.1924e-14),
    25: (0.0, 1.4217e-05, -4.48626e-08, -4.31178e-10, 0.0, 0.0),
    26: (0.0, 1.3266e-05, -3.94819e-08, -2.41699e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11, d14, d22, d26, d30):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (106.644, 1.26, (1.92286, 20.9)),  # 1
        (84.093, 6.26, (1.59282, 68.6)),
        (-38481.902, d3, None),
        (53.441, 1.3, (1.7725, 49.6)),
        (14.888, 8.96, None),  # 5
        (-78.144, 1.54, (1.76802, 49.2)),
        (115.746, 0.2, None),
        (38.92, 5.24, (1.85478, 24.8)),
        (-173.218, 2.68, None),
        (-30.433, 1.39, (1.59282, 68.6)),  # 10
        (571.595, d11, None),
        (INF, 1.5, None),  # 12: stop
        (30.686, 2.41, (1.6935, 53.2)),
        (58.89, d14, None),
        (20.501, 0.9, (1.95375, 32.3)),  # 15
        (15.719, 5.87, (1.497, 81.6)),
        (-645.614, 2.38, None),
        (-82.826, 2.97, (1.60342, 38)),
        (-24.735, 1.0, (1.85451, 25.2)),
        (-64.612, 0.2, None),  # 20
        (34.133, 6.2, (1.497, 81.5)),
        (-22.071, d22, None),
        (-37.014, 1.8, (1.94595, 18)),
        (-29.31, 1.1, None),
        (-53.211, 1.0, (1.76802, 49.2)),  # 25
        (45.672, d26, None),
        (73.114, 1.78, (1.59349, 67)),
        (175.162, 5.14, None),
        (-20.549, 1.0, (1.8042, 46.5)),
        (-29.53, d30, None),  # 30
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12574644B2/example-3")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
