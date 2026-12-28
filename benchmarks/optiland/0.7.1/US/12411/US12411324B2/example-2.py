"""US12411324B2/example-2: zoom lens, 17 elements, 9.27 to 17.46 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d11, d17, d25, d28
    1: (9.27, 4.12, 64.34, 19.78, 1.35, 2.66, 1.62, 3.13),
    2: (12.8, 4.12, 58.27, 9.25, 1.41, 2.73, 1.86, 10.67),
    3: (17.46, 4.12, 51.1, 2.0, 1.4, 2.71, 2.0, 20.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -8.50776e-06, 1.14899e-08, -8.44163e-12, 3.70796e-15, 0.0),
    2: (-1.75103, 3.67876e-05, -1.21075e-07, 2.76245e-11, 1.64998e-13, -1.20578e-16),
    5: (0.0, 6.19388e-06, -8.51252e-08, 1.61905e-10, 0.0, 0.0),
    6: (2.88261, 2.27718e-05, -2.18414e-08, 2.74384e-11, 0.0, 0.0),
    26: (0.0, -4.20828e-05, 2.55787e-08, -4.64042e-10, 6.61699e-12, 4.68151e-15),
}  # fmt: skip


def rows(d10, d11, d17, d25, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (41.574, 3.5, (1.58313, 59.4)),  # 1
        (13.158, 8.7, None),
        (62.75, 2.3, (1.7725, 49.6)),
        (21.374, 6.69, None),
        (137.929, 2.3, (1.854, 40.4)),  # 5
        (27.16, 6.58, None),
        (-33.966, 1.2, (1.497, 81.5)),
        (33.106, 0.2, None),
        (27.579, 6.16, (1.738, 32.3)),
        (-57.136, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (16.161, 1.0, (1.92286, 18.9)),
        (10.885, 4.57, (1.5784, 62.8)),
        (165.918, 1.11, None),
        (-50.285, 1.0, (1.8707, 40.7)),  # 15
        (12.492, 4.81, (1.84666, 23.9)),
        (-54.788, d17, None),
        (18.101, 1.2, (1.91082, 35.3)),
        (12.663, 7.47, (1.497, 81.5)),
        (-18.043, 0.2, None),  # 20
        (-22.014, 1.1, (1.90043, 37.4)),
        (-193.865, 0.2, None),
        (19.5, 1.5, (1.95375, 32.3)),
        (12.666, 7.22, (1.497, 81.5)),
        (-58.816, d25, None),  # 25
        (-77.191, 1.5, (1.854, 40.4)),
        (21.824, 6.54, (1.497, 81.5)),
        (-54.068, d28, None),
        (-248.857, 3.55, (1.84666, 23.8)),
        (-63.598, 15.37, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12411324B2/example-2")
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
