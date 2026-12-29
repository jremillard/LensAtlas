"""US9939621B2/example-1: zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17
    1: (10.3, 3.56, 38.5, 17.948, 1.6, 5.138, 13.24129),
    2: (18.383, None, None, 7.23, 6.325, 7.347, 13.205205),
    3: (29.1, 5.66, 15.7, 2.253, 11.865, 10.568, 13.146037),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.341e-04, 4.946e-06, -2.851e-08, 0.0),
    4: (0.0, -1.733e-04, 4.608e-06, -2.877e-09, -4.422e-10),
    7: (0.0, -6.445e-05, -1.03e-06, 3.176e-08, 1.259e-11),
    14: (0.0, 5.106e-04, -1.42e-05, -1.448e-07, 1.178e-08),
    15: (0.0, 7.701e-04, -1.866e-05, 1.925e-07, 0.0),
    16: (0.0, 1.161e-04, 1.252e-06, -3.371e-08, 1.439e-10),
    17: (0.0, 1.152e-04, 1.558e-06, -2.62e-08, 8.016e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (72.401, 0.8, (1.603, 65.44)),  # 1
        (8.933, 3.247, None),
        (81.43, 1.0, (1.623, 58.163)),
        (14.381, 0.217, None),
        (11.61, 2.3, (2.001, 25.455)),  # 5
        (16.466, d6, None),
        (17.188, 2.688, (1.623, 58.163)),
        (-8.884, 0.8, (1.603, 38.028)),
        (-46.602, 1.5, None),
        (INF, 2.989, None),  # 10: stop
        (18.062, 0.8, (1.583, 46.422)),
        (6.945, 3.024, (1.498, 82.57)),
        (-30.319, d13, None),
        (95.105, 0.8, (1.623, 58.163)),
        (11.725, d15, None),  # 15
        (-30.246, 2.9, (1.583, 59.46)),
        (-11.506, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/example-1")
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
    lens = build(table, focal / (f_number or 4), angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
