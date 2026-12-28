"""US11513307B2/embodiment-2: zoom lens, 16 elements, 13.31 to 17.29 mm, f/2.57 to 2.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d11, d13, d15, d16, d19, d22, d27
    1: (13.31, 2.57, 45.5, 79.56, 4.98, 19.11, 12.89, 2.5, 3.01, 2.0),
    2: (15.45, 2.6, 41.23, 60.0, 11.93, 25.81, 9.39, 2.54, 3.48, 10.91),
    3: (17.29, 2.6, 38.07, 42.94, 20.62, 32.01, 3.87, 4.57, 2.2, 17.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.45572e-06, -1.02519e-09, 5.16476e-13, -1.44875e-16, 2.07693e-20),
    3: (0.0, -3.54628e-06, 1.89251e-09, -2.53514e-12, 2.5244e-15, -9.46913e-19),
}  # fmt: skip


def rows(d11, d13, d15, d16, d19, d22, d27):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (330.256, 5.0, (1.6516, 58.5)),  # 1
        (55.262, 27.84, None),
        (84.396, 3.0, (1.83481, 42.7)),
        (36.392, 15.53, None),
        (-58.066, 2.0, (1.43875, 94.7)),  # 5
        (49.389, 14.43, None),
        (-112.104, 2.0, (1.7725, 49.6)),
        (554.177, 4.0, None),
        (95.914, 2.3, (1.92286, 20.9)),
        (59.911, 11.71, (1.60342, 38)),  # 10
        (-52.551, d11, None),
        (71.75, 2.75, (1.58913, 61.1)),
        (139.42, d13, None),
        (82.451, 2.78, (1.80518, 25.5)),
        (727.084, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (97.753, 3.33, (1.51633, 64.1)),
        (-56.305, 1.3, (1.90366, 31.3)),
        (-110.664, d19, None),
        (-161.174, 1.2, (1.90366, 31.3)),  # 20
        (29.682, 4.9, (1.51633, 64.1)),
        (-53.464, d22, None),
        (-26.413, 1.3, (1.90366, 31.3)),
        (86.88, 4.7, (1.51633, 64.1)),
        (-40.873, 1.0, None),  # 25
        (195.67, 9.13, (1.497, 81.5)),
        (-31.111, d27, None),
        (101.853, 4.34, (1.8081, 22.8)),
        (-167.363, 5.0, None),
        (INF, 37.0, (1.51633, 64.1)),  # 30
        (INF, 4.0, None),
        (INF, 19.5, (1.80518, 25.4)),
        (INF, 5.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11513307B2/embodiment-2")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
