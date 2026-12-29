"""US9939621B2/example-4: zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. Optiland 0.7.1.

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
    1: (10.3, 3.56, 38.5, 18.449, 1.6, 5.178, 13.294062),
    2: (18.719, None, None, 7.402, 6.578, 7.477, 13.287802),
    3: (29.1, 5.66, 15.7, 2.629, 12.02, 10.578, 13.278556),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -8.371e-07, 3.721e-06, -2.59e-08, 0.0),
    4: (0.0, -4.169e-06, 3.663e-06, 6.939e-09, -4.421e-10),
    7: (0.0, -7.051e-05, -5.833e-07, 3.934e-08, -8.656e-10),
    14: (0.0, 5.363e-04, -1.981e-05, 3.911e-07, -5.635e-09),
    15: (0.0, 7.643e-04, -1.714e-05, 1.457e-07, 0.0),
    16: (0.0, 7.12e-05, 3.106e-06, -5.397e-08, 2.399e-10),
    17: (0.0, 9.425e-05, 2.054e-06, -2.025e-08, 1.922e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (106.318, 0.8, (1.603, 65.44)),  # 1
        (10.056, 2.861, None),
        (143.575, 1.0, (1.623, 58.163)),
        (14.071, 0.423, None),
        (11.12, 2.3, (2.001, 25.455)),  # 5
        (15.538, d6, None),
        (13.167, 0.8, (1.689, 31.16)),
        (10.273, 2.367, (1.498, 82.57)),
        (-30.189, 1.5, None),
        (INF, 2.779, None),  # 10: stop
        (18.41, 0.8, (1.583, 46.422)),
        (7.012, 3.193, (1.498, 82.57)),
        (-30.652, d13, None),
        (63.684, 0.8, (1.623, 58.163)),
        (11.5, d15, None),  # 15
        (-27.536, 2.9, (1.583, 59.46)),
        (-11.202, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/example-4")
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
