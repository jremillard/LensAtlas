"""US8018659B2/example-21: zoom lens, 13 elements, 6.053 to 29.96 mm, f/3.93 to 4.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d14, d15, d20, d22
    1: (6.05258, 3.9319, 36.7, 0.59813, 9.13911, 5.89781, 3.43477, 5.93878),
    2: (13.53416, 3.9936, 15.7, 6.0372, 3.70289, 5.58816, 3.58672, 6.09094),
    3: (29.95986, 4.9005, 7.2, 8.3354, 1.40179, 1.20014, 12.57052, 1.50072),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.0776, -4.9141e-05, -1.716e-07, -1.3616e-09),
    8: (-0.0823, -7.7052e-05, 2.0957e-06, -9.2575e-09),
    9: (0.1349, -2.2956e-05, -5.7365e-07, 2.2042e-09),
    12: (-0.0767, -1.7182e-03, -3.8733e-05, -8.4406e-07),
    13: (-0.2183, -1.8719e-03, -9.1285e-05, 4.4244e-06),
    14: (0.0761, -1.581e-03, -1.4913e-05, -3.0111e-07),
    16: (-0.6292, -2.2132e-05, 3.7419e-06, 1.4581e-07),
    17: (10.3737, 2.1824e-04, 2.3661e-06, 1.7479e-07),
    21: (-1.4069, 1.776e-05, -3.9515e-06, -6.1963e-07),
}  # fmt: skip


def rows(d9, d14, d15, d20, d22):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (67.5141, 0.8, (2.14352, 17.77)),  # 1
        (12.4629, 1.7, None),
        (INF, 10.5, (2.14352, 17.77)),
        (INF, 0.2, None),
        (28.3077, 2.3, (1.883, 40.76)),  # 5
        (-42.1221, 0.15, None),
        (26.4718, 2.5, (1.8061, 40.92)),
        (-24.2438, 0.1, (1.63494, 23.22)),
        (-42.8986, d9, None),
        (-41.5701, 0.5, (1.83481, 42.71)),  # 10
        (6.7905, 1.2, None),
        (-16.3859, 0.5, (1.816, 46.62)),
        (25.397, 0.75, (1.7, 17)),
        (-15.4254, d14, None),
        (INF, d15, None),  # 15: stop
        (6.4966, 2.5, (1.83481, 42.71)),
        (-47.8593, 0.15, None),
        (8.7182, 1.6, (1.6968, 55.53)),
        (-81.2701, 0.5, (2.00069, 25.46)),
        (4.3478, d20, None),  # 20
        (17.8837, 1.6, (1.5254, 56.25)),
        (-24.7081, d22, None),
        (-8.9832, 0.6, (2.14352, 17.77)),
        (-34.0351, 0.15, None),
        (13.3837, 3.2, (1.48749, 70.23)),  # 25
        (-8.3263, 0.7, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.7998, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-21")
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
