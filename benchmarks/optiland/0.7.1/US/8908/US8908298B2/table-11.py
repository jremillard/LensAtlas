"""US8908298B2/table-11: zoom lens, 17 elements, 16.48 to 67.9 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d25, d30
    1: (16.48, 4.1, 42.0, 3.1, 15.25, 2.35, 18.25, 43.026112),
    2: (34.99, 4.1, 22.1, 6.588, 4.713, 13.393, 7.207, 59.312023),
    3: (67.9, 4.1, 11.6, 36.002, 2.1, 18.419, 2.18, 70.653984),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.044e-05, -7.446e-08, 2.799e-10, -6.811e-13),
    21: (0.0, -1.28e-05, 3.282e-10, 0.0, 0.0),
    27: (0.0, -1.422e-06, 4.702e-09, -7.839e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d22, d25, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (681.184, 1.8, (1.84666, 23.8)),  # 1
        (123.356, 4.977, (1.6968, 55.5)),
        (-1150.833, 0.1, None),
        (57.158, 3.702, (1.72916, 54.7)),
        (129.446, d5, None),  # 5
        (62.744, 0.08, (1.527, 43.7)),
        (49.96, 1.2, (1.883, 40.8)),
        (14.0, 6.951, None),
        (-34.033, 1.2, (1.83481, 42.7)),
        (27.582, 0.201, None),  # 10
        (25.564, 7.335, (1.64524, 33.5)),
        (-21.922, 2.373, None),
        (-24.993, 1.0, (1.80061, 47)),
        (-154.434, d14, None),
        (INF, 0.007, None),  # 15: stop
        (68.863, 1.159, (1.497, 81.6)),
        (84.777, 0.104, None),
        (26.154, 1.0, (1.84699, 23.8)),
        (18.248, 6.939, (1.48749, 70.2)),
        (-105.82, 0.148, None),  # 20
        (33.129, 4.871, (1.59198, 40.9)),
        (-53.42, d22, None),
        (-47.539, 3.46, (1.847, 23.8)),
        (-16.082, 1.0, (1.80241, 46.6)),
        (42.956, d25, None),  # 25
        (83.795, 5.074, (1.497, 81.6)),
        (-24.969, 0.1, None),
        (82.991, 6.933, (1.497, 81.6)),
        (-18.08, 1.1, (1.84699, 25.4)),
        (-57.049, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908298B2/table-11")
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
