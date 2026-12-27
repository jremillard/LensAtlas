"""US8503093B2/example-7: zoom lens, 6 elements, 3.63 to 15.4 mm, f/2.79 to 6.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (3.63, 2.79, 43.28, 9.136, 2.991, 0.764726),
    2: (7.48, 4.12, None, 3.354, 6.974, 0.769358),
    3: (15.4, 6.88, None, 0.547, 15.179, 0.786095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.645, 8.6211e-05, -2.1308e-04, 2.6762e-05, -1.2594e-07),
    4: (0.0, -9.2497e-04, -2.0163e-04, 3.0631e-05, -8.6828e-07),
    6: (1.043, -3.023e-03, -1.8165e-04, -9.9188e-06, 0.0),
    7: (-7.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 9.2424e-04, -6.6053e-05, 1.9619e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-98.8377, 0.7, (1.741, 52.7)),  # 1
        (3.978, 1.3, None),
        (11.999, 1.65, (1.632, 23.4)),
        (-281.3669, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.3972, 1.25, (1.59201, 67.1)),
        (-9.5474, 0.1, None),
        (4.0, 1.25, (1.7725, 49.6)),
        (77.2082, 0.4, (1.90366, 31.3)),
        (2.3927, d10, None),  # 10
        (20.6616, 1.6, (1.5311, 56)),
        (-10.2673, 1.247, None),
        (INF, 0.71, (1.5168, 64.1)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8503093B2/example-7")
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
