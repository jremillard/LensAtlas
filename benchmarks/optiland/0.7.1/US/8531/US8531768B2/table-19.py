"""US8531768B2/table-19: zoom lens, 9 elements, 16.22 to 53.51 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d20
    1: (16.22, 3.6, 46.0, 24.001, 4.388, 10.202, 3.179734),
    2: (29.74, 5.2, 25.4, 9.96, 22.117, 6.266, 3.17758),
    3: (53.51, 5.8, 14.9, 2.082, 46.545, 1.0, 3.172124),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.252e-04, 4.141e-07, -1.069e-09),
    4: (0.0, -1.457e-04, 4.617e-07, -1.26e-09),
    8: (-1.456, 2.128e-05, 7.923e-08, 0.0),
    9: (0.0, 6.995e-05, -1.187e-07, 0.0),
    17: (0.0, 1.646e-06, -5.232e-08, 4.156e-11),
    18: (0.0, 2.021e-05, -8.821e-08, 8.4e-11),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (232.866, 1.2, (1.8042, 46.5)),  # 1
        (15.783, 5.522, None),
        (55.984, 1.4, (1.54358, 55.7)),
        (31.854, 0.109, None),
        (37.066, 2.557, (1.84666, 23.8)),  # 5
        (241.925, d6, None),
        (INF, 0.2, None),  # 7: stop
        (14.361, 3.458, (1.6935, 53.2)),
        (-31.575, 0.1, None),
        (28.472, 2.793, (1.48749, 70.4)),  # 10
        (-42.946, 2.0, (1.69895, 30)),
        (11.207, 2.353, None),
        (-55.437, 1.614, (1.6968, 55.5)),
        (-15.296, 1.164, None),
        (-263.247, 0.8, (1.72916, 54.7)),  # 15
        (23.246, d16, None),
        (-283.576, 4.922, (1.54358, 55.7)),
        (-28.643, d18, None),
        (INF, 2.0, (1.5168, 64.2)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8531768B2/table-19")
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
