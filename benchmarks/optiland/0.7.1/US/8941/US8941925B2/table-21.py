"""US8941925B2/table-21: zoom lens, 13 elements, 4.6 to 131.65 mm, f/3.4 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d22, d24, d26
    1: (4.6, 3.4, 40.2, 0.5, 20.235, 2.758, 2.8, 4.553, 1.124902),
    2: (24.61, 5.2, 9.0, 21.193, 6.411, 6.191, 3.689, 9.742, 1.122004),
    3: (131.65, 5.7, 1.7, 36.969, 0.595, 2.153, 14.7, 6.46, 1.116893),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -8.226e-04, -4.248e-06, 2.355e-06, -7.956e-08),
    9: (0.0, -7.621e-04, 8.735e-06, 2.04e-06, -7.203e-08),
    14: (-1.0, -1.168e-04, -9.074e-06, 4.438e-08, -6.724e-08),
    15: (0.0, -2.755e-04, 3.132e-06, -1.749e-06, 0.0),
    19: (0.0, 2.355e-04, 4.099e-05, 9.986e-07, 0.0),
    20: (0.0, 3.069e-04, 2.513e-05, 2.058e-06, 0.0),
    21: (0.0, -2.564e-04, 1.422e-04, -1.086e-05, 1.806e-07),
    22: (0.0, -1.886e-04, 1.147e-04, -6.573e-06, 0.0),
    23: (0.0, -5.074e-05, 3.754e-06, -7.97e-07, 9.041e-09),
    24: (0.0, -6.235e-05, 1.314e-06, -9.75e-07, 1.582e-08),
}  # fmt: skip


def rows(d5, d12, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (49.106, 1.2, (1.834, 37.3)),  # 1
        (25.975, 3.867, (1.437, 95.1)),
        (2072.123, 0.1, None),
        (27.591, 2.923, (1.59282, 68.6)),
        (205.675, d5, None),  # 5
        (23.356, 0.7, (1.8042, 46.5)),
        (5.248, 3.145, None),
        (-14.217, 0.8, (1.75501, 51.2)),
        (17.035, 0.4, None),
        (13.816, 0.6, (1.82999, 45.3)),  # 10
        (10.856, 1.599, (1.92286, 20.9)),
        (87.793, d12, None),
        (INF, 0.0, None),  # 13: stop
        (6.689, 2.716, (1.58313, 59.5)),
        (-26.365, 0.1, None),  # 15
        (10.366, 1.561, (1.57146, 57.7)),
        (-15.782, 0.5, (1.91082, 35.2)),
        (5.847, 0.643, None),
        (11.048, 1.591, (1.58313, 59.5)),
        (-11.623, d20, None),  # 20
        (-24.619, 0.8, (1.75501, 51.2)),
        (23.629, d22, None),
        (11.863, 2.2, (1.54358, 55.7)),
        (173.559, d24, None),
        (INF, 0.8, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8941925B2/table-21")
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
