"""US9939621B2/example-9: zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17, d19
    1: (10.3, 3.56, 38.5, 19.238, 1.6, 3.879, 0.3, 13.265425),
    2: (20.399, None, None, 6.325, 7.004, 7.526, 0.525, 13.226254),
    3: (29.1, 5.66, 15.7, 2.465, 11.124, 11.128, 0.3, 13.184738),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.574e-04, 4.358e-06, -2.353e-08, 0.0),
    4: (0.0, -2.003e-04, 4.247e-06, -1.333e-09, -3.237e-10),
    7: (0.0, -5.432e-05, -7.941e-07, 4.408e-08, -9.972e-10),
    14: (0.0, -1.087e-04, 1.017e-05, -2.054e-07, 2.789e-10),
    15: (0.0, 2.298e-05, 9.118e-06, -1.945e-07, 0.0),
    16: (0.0, 1.332e-04, -2.972e-07, -1.673e-08, 1.213e-11),
    17: (0.0, 1.279e-04, 1.508e-07, -1.498e-08, -3.985e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (46.214, 0.8, (1.603, 65.44)),  # 1
        (9.455, 3.704, None),
        (66.876, 1.0, (1.623, 58.163)),
        (13.627, 0.251, None),
        (11.862, 2.3, (2.001, 25.455)),  # 5
        (16.694, d6, None),
        (17.515, 2.406, (1.623, 58.163)),
        (-9.943, 0.8, (1.603, 38.028)),
        (-66.732, 1.5, None),
        (INF, 2.92, None),  # 10: stop
        (17.632, 0.8, (1.583, 46.422)),
        (7.009, 2.942, (1.498, 82.57)),
        (-32.172, d13, None),
        (50.543, 0.8, (1.623, 58.163)),
        (11.2, d15, None),  # 15
        (-39.592, 2.522, (1.583, 59.46)),
        (-13.816, d17, None),
        (1000.0, 1.138, (1.583, 59.46)),
        (-185.156, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/example-9")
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
