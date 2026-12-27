"""US11899190B2/example-4: zoom lens, 11 elements, 20.804 to 57.627 mm, f/3.5 to 5.66. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d17, d19
    1: (20.8042, 3.50109, 46.4451, 0.5, 20.1234, 3.0881, 10.9833),
    2: (34.6249, 4.41409, None, 8.6233, 8.4778, 5.134, 20.7048),
    3: (57.6268, 5.65525, None, 24.1729, 2.4597, 5.891, 36.2704),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (0.0, 1.1877e-05, -1.36194e-07, 3.5336e-09, -4.08877e-12, -1.76149e-13, 0.0),
    12: (0.0, 4.53798e-05, -2.77454e-07, 8.46457e-09, -5.88179e-11, 0.0, 0.0),
    18: (0.0, 2.45719e-04, -4.54997e-06, 8.76814e-08, -1.13094e-09, 7.6102e-12, -1.04239e-14),
    19: (0.0, 2.44105e-04, -3.68164e-06, 4.71067e-08, -2.84536e-10, -1.57769e-12, 2.4858e-14),
}  # fmt: skip


def rows(d2, d9, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (69.8276, 4.2468, (1.58913, 61.3)),  # 1
        (331.7301, d2, None),
        (53.606, 1.1, (2.001, 29.1)),
        (14.9011, 9.2528, None),
        (-63.5428, 3.575, (1.59283, 68.6)),  # 5
        (17.8668, 8.74, (1.85883, 30)),
        (-46.6985, 0.4616, None),
        (-37.1741, 0.8, (1.834, 37.3)),
        (311.0603, d9, None),
        (INF, 1.4, None),  # 10: stop
        (18.5638, 3.54, (1.80998, 40.9)),
        (90.8299, 1.8565, None),
        (41.5567, 3.2327, (1.497, 81.6)),
        (-41.5567, 1.2184, None),
        (-1357.3592, 0.6, (1.85, 32.4)),  # 15
        (9.8107, 4.876, (1.59283, 68.6)),
        (-33.1712, d17, None),
        (-27.4357, 1.4948, (1.58313, 59.5)),
        (191.0158, d19, None),
        (-47.867, 2.7387, (1.92286, 20.9)),  # 20
        (-34.3471, 22.0525, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11899190B2/example-4")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
