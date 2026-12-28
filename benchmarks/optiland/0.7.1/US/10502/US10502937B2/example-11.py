"""US10502937B2/example-11: zoom lens, 13 elements, 3.715 to 52.569 mm, f/1.63 to 4.61. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19, d26
    1: (3.715, 1.632, 49.05, 0.672, 40.716, 23.62, 1.797, 3.485, 3.499327),
    2: (12.998, 2.832, 16.35, 22.587, 18.801, 8.272, 6.383, 14.247, 3.500319),
    3: (52.569, 4.61, 4.15, 40.09, 1.298, 1.292, 21.614, 5.996, 3.501679),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.1333e-04, -5.7273e-06, 6.8151e-08, -4.1628e-10, 1.0339e-12),
    9: (0.0, 4.2826e-05, -6.4395e-06, 8.3493e-08, -5.5514e-10, 1.4091e-12),
    13: (0.0, -1.2498e-05, 7.7352e-08, -1.3419e-09, 3.7183e-12, -2.2084e-13),
    14: (0.0, 1.4861e-05, 8.5805e-08, -5.6752e-10, -3.7301e-11, 5.0346e-14),
    18: (0.0, 3.8722e-04, -1.0711e-05, 1.4156e-07, -5.8957e-10, -2.5601e-12),
    19: (0.0, 3.6419e-04, -1.1035e-05, 5.7766e-08, 1.8271e-09, -2.4222e-11),
    20: (0.0, -9.5913e-06, -3.2339e-07, -6.0866e-08, 1.59e-09, -2.2086e-11),
    21: (0.0, 2.3047e-04, -4.4458e-06, 7.4719e-08, -1.5001e-09, 5.2578e-12),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (243.515, 1.4, (1.8, 29.84)),  # 1
        (36.227, 9.104, (1.497, 81.54)),
        (-3770.163, 0.142, None),
        (47.688, 5.65, (1.883, 40.76)),
        (1065.342, d5, None),  # 5
        (-798.882, 0.8, (1.755, 52.32)),
        (11.407, 6.272, None),
        (-64.584, 0.8, (1.85135, 40.1)),
        (12.632, 2.34, None),
        (30.643, 3.45, (2.00069, 25.46)),  # 10
        (-65.636, d11, None),
        (INF, d12, None),  # 12: stop
        (17.875, 4.132, (1.8061, 40.88)),
        (1079.792, 4.587, None),
        (21.261, 0.553, (1.85478, 24.8)),  # 15
        (9.165, 5.65, (1.497, 81.54)),
        (-39.954, d17, None),
        (-33.009, 1.366, (1.51633, 64.14)),
        (10.2, d19, None),
        (11.74, 5.0, (1.59201, 67.02)),  # 20
        (-30.538, 0.7, None),
        (56.202, 0.55, (1.91082, 35.25)),
        (8.6, 6.306, (1.59282, 68.63)),
        (-17.0, 1.344, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10502937B2/example-11")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
