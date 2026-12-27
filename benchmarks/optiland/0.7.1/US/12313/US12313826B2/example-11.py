"""US12313826B2/example-11: zoom lens, 17 elements, 4.429 to 523.001 mm, f/2.82 to 8.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d8, d17, d26, d29, d32, d36
    1: (4.429, 2.82, 42.718, 0.75, 80.493, 2.275, 14.58, 6.065, 0.5412),
    2: (14.376, 3.65, None, 41.177, 34.159, 10.638, 16.417, 4.795, 0.540842),
    3: (523.001, 8.128, None, 143.201, 1.024, 22.193, 33.124, 2.012, 0.542029),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -3.21091e-05, -8.68271e-08, 0.0),
    21: (0.0, 3.10451e-05, -2.93413e-08, 7.5972e-10),
    30: (0.0, -1.73347e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d17, d26, d29, d32, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (825.93933, 2.9, (1.804, 46.6)),  # 1
        (112.39133, 7.8, (1.437, 95.1)),
        (-453.66816, 0.1, None),
        (115.4917, 6.3, (1.49782, 82.57)),
        (9088.6642, 0.1, None),  # 5
        (INF, 0.0, None),
        (133.81125, 4.7, (1.49782, 82.57)),
        (571.60343, d8, None),
        (55.85227, 1.3, (1.87071, 40.73)),
        (13.94864, 7.0, None),  # 10
        (-32.19593, 1.2, (1.8042, 46.5)),
        (57.84873, 0.1, None),
        (28.64191, 3.8, (1.902, 25.26)),
        (-70.26333, 1.6, None),
        (-20.59922, 1.0, (1.68348, 54.8)),  # 15
        (39.38825, 1.8, (1.92286, 20.88)),
        (139.67089, d17, None),
        (INF, 0.6, None),  # 18: stop
        (INF, 1.106, None),
        (13.03513, 4.1, (1.4971, 81.56)),  # 20
        (-80.65458, 2.8, None),
        (26.48603, 1.2, (1.91082, 35.25)),
        (11.88277, 2.0, None),
        (14.86421, 1.2, (1.7725, 49.62)),
        (11.8736, 3.6, (1.49782, 82.57)),  # 25
        (-35.53498, d26, None),
        (509.89664, 1.2, (1.53172, 48.78)),
        (-22.32829, 0.7, (1.497, 81.61)),
        (17.44965, d29, None),
        (18.42875, 2.0, (1.58913, 61.22)),  # 30
        (-31.60931, 0.6, (1.7552, 27.57)),
        (-241.53196, d32, None),
        (INF, 0.4, (1.5168, 63.88)),
        (INF, 0.7, None),
        (INF, 0.5, (1.5168, 63.88)),  # 35
        (INF, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12313826B2/example-11")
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
