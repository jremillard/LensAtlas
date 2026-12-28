"""US8699146B2/table-13: zoom lens, 8 elements, 4.7 to 45.4 mm, f/3.2 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d15, d17, d21
    1: (4.7, 3.2, 42.2, 0.45, 12.863, 3.2, 4.984, 0.590115),
    2: (16.0, 4.6, 13.6, 11.746, 3.594, 4.694, 9.668, 0.590349),
    3: (45.4, 6.0, 4.9, 22.222, 0.51, 15.784, 4.981, 0.592657),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.395e-04, -1.946e-06, -3.33e-07, -7.559e-08),
    10: (0.0, -6.272e-04, 2.288e-05, -2.829e-06, 0.0),
    12: (-1.0, -3.28e-04, 1.099e-04, -3.866e-05, 0.0),
    13: (0.0, 6.816e-05, -4.645e-04, 2.208e-05, 0.0),
    14: (0.0, 2.722e-04, -9.748e-04, 1.127e-04, 0.0),
    15: (0.0, 1.421e-03, -7.549e-04, 1.411e-04, 0.0),
    16: (0.0, -2.669e-07, -1.001e-04, 5.538e-06, -1.129e-07),
    17: (0.0, -7.003e-06, -1.081e-04, 5.394e-06, -9.902e-08),
}  # fmt: skip


def rows(d4, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (21.496, 0.9, (1.84666, 23.8)),  # 1
        (16.112, 0.32, None),
        (17.256, 2.99, (1.618, 63.4)),
        (-460.464, d4, None),
        (322.444, 0.6, (1.83481, 42.7)),  # 5
        (5.089, 2.0, None),
        (55.73, 0.5, (1.618, 63.4)),
        (6.834, 0.05, None),
        (6.191, 1.94, (1.6355, 23.6)),
        (41.385, d10, None),  # 10
        (INF, 0.6, None),  # 11: stop
        (4.303, 2.5, (1.497, 81.6)),
        (-9.117, 0.1, None),
        (9.342, 1.0, (1.60641, 27.2)),
        (3.788, d15, None),  # 15
        (17.0, 1.45, (1.54358, 55.7)),
        (81.604, d17, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8699146B2/table-13")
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
