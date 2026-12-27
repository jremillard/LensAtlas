"""US10353184B2/example-4: zoom lens, 11 elements, 9.191 to 25.233 mm, f/1.48 to 2.95. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d2, d4, d8, d9, d17, d21, d23
    1: (9.1915, 1.48116, 40.7489, 1.4771, 12.3498, 10.2773, 1.28, 7.9575, 1.4993, 1.392317),
    2: (15.229, 2.90757, None, 7.665, 9.4834, 4.7667, 1.06, 10.0834, 4.4378, 1.397059),
    3: (25.2328, 2.94907, None, 15.374, 7.5045, 1.04, 1.06, 13.8166, 8.0463, 1.374662),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.52895e-05, -2.54094e-07, 6.97175e-10, -8.67076e-13, 0.0),
    4: (-0.115288, 3.34313e-05, -1.07505e-07, 4.09875e-10, -1.69993e-11, 0.0),
    10: (0.0, -5.45223e-05, 4.08952e-08, -9.0326e-10, -3.31735e-12, 0.0),
    11: (0.0, 6.94038e-05, -6.85222e-08, -2.99267e-10, -6.8642e-13, 0.0),
    16: (0.0, 5.71127e-05, 1.13527e-07, 1.07656e-08, 0.0, 0.0),
    17: (0.0, 7.40379e-05, 2.54552e-07, 2.03115e-08, 0.0, 0.0),
    18: (6.03182, 4.6501e-05, 1.15539e-06, -7.09617e-08, 3.39497e-10, 3.99672e-19),
    19: (-8.2594, 1.24985e-04, -2.58047e-06, -4.7306e-08, 4.86309e-10, -1.09729e-20),
    20: (-13.1885, -1.98818e-03, 4.15475e-05, -5.65801e-07, 4.18748e-09, -4.70055e-22),
    21: (-4.18436, -1.99607e-03, 4.7518e-05, -6.23475e-07, 3.9136e-09, 3.83457e-21),
}  # fmt: skip


def rows(d2, d4, d8, d9, d17, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (74.3134, 2.4709, (1.72916, 54.7)),  # 1
        (-379.0818, d2, None),
        (-72.0397, 1.0, (1.805, 40.9)),
        (16.4405, d4, None),
        (-10.2794, 0.3, (1.5168, 64.2)),  # 5
        (104.247, 0.005, (1.56732, 42.8)),
        (104.247, 2.2199, (2.00272, 19.3)),
        (-36.7182, d8, None),
        (INF, d9, None),  # 9: stop
        (14.6695, 5.4127, (1.55332, 71.5)),  # 10
        (-23.1826, 1.3605, None),
        (12.5219, 3.6089, (1.437, 95.1)),
        (-64.6657, 0.5, None),
        (290.247, 0.3, (1.84666, 23.8)),
        (10.0263, 1.8113, None),  # 15
        (15.4193, 2.5875, (1.58575, 59.5)),
        (84.2247, d17, None),
        (37.8825, 2.5985, (1.68893, 31.2)),
        (-24.6824, 2.6034, None),
        (21.0183, 0.58, (1.6968, 55.5)),  # 20
        (9.6078, d21, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10353184B2/example-4")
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
