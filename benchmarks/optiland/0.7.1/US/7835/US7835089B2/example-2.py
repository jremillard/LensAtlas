"""US7835089B2/example-2: zoom lens, 12 elements, 5.152 to 24.236 mm, f/4.08 to 6.07. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d17, d20, d23, d27
    1: (5.15199, 4.08367, 40.16795, 0.5, 8.95018, 8.666, 1.0, 6.17383, 0.599598),
    2: (10.14958, 4.47159, None, 5.2048, 4.24539, 5.68519, 2.1819, 7.97272, 0.598863),
    3: (24.23632, 6.0696, None, 8.85022, 0.6, 1.0, 2.42232, 12.41749, 0.596872),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.7564e-05, -9.2205e-08, -6.8236e-09),
    6: (0.0, 2.2928e-05, 1.1536e-07, -5.2881e-09),
    8: (0.0, -4.4369e-04, -3.3119e-06, -3.3901e-08),
    14: (0.0, 3.6738e-05, -5.0097e-07, 0.0),
    18: (2.7416, -2.7725e-04, 2.0426e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d17, d20, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (28.0669, 0.7, (1.92286, 20.88)),  # 1
        (9.0068, 2.68, None),
        (INF, 8.4, (1.84666, 23.78)),
        (INF, 0.2, None),
        (13.4622, 2.55, (1.6935, 53.22)),  # 5
        (-17.3557, d6, None),
        (-34.4164, 0.7, (1.76546, 46.73)),
        (6.3406, 1.0, None),
        (-20.2197, 0.5, (1.882997, 40.76)),
        (7.3962, 1.8, (1.92286, 20.88)),  # 10
        (-76.131, d11, None),
        (INF, 0.3, None),  # 12: stop
        (8.9612, 1.3, (1.6935, 53.22)),
        (-31.5432, 0.1, None),
        (6.9664, 1.55, (1.518229, 58.93)),  # 15
        (-12.2345, 0.4, (1.882997, 40.76)),
        (7.8809, d17, None),
        (14.0041, 3.45, (1.6935, 53.22)),
        (-5.5107, 0.65, (1.903658, 31.31)),
        (-10.7103, d20, None),  # 20
        (16.3845, 2.6, (1.603001, 65.44)),
        (-7.2652, 0.5, (1.834, 37.16)),
        (14.16, d23, None),
        (INF, 0.21, (1.51633, 64.14)),
        (INF, 1.0, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7835089B2/example-2")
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
