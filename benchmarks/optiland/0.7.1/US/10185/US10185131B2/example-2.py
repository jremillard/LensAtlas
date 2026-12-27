"""US10185131B2/example-2: zoom lens, 8 elements, 9.08 to 18.16 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d16
    1: (9.08, 3.6, 56.07, 9.97, 4.61, 1.34),
    2: (13.15, 4.8, None, 4.07, 4.42, 4.77),
    3: (18.16, 5.8, None, 0.7, 3.74, 9.73),
}

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, -3.94816e-06, -3.59209e-08),
    7: (0.0, -1.48954e-04, -1.15798e-06),
    8: (0.225, 1.19934e-04, -7.57507e-07),
    15: (0.0, 7.84266e-05, 1.28333e-06),
    16: (0.0, 1.40842e-04, 0.0),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (24.241, 0.8, (1.80139, 45.45)),  # 1
        (10.305, 4.67, None),
        (54.715, 0.8, (1.72916, 54.68)),
        (12.746, 4.73, None),
        (14.608, 2.0, (1.84666, 23.78)),  # 5
        (21.299, d6, None),
        (11.088, 2.96, (1.7432, 49.34)),
        (-24.868, 1.0, None),
        (INF, 1.0, None),  # 9: stop
        (-55.769, 0.8, (1.90366, 31.32)),  # 10
        (8.696, 3.26, (1.497, 81.61)),
        (-8.898, d12, None),
        (-21.306, 2.3, (1.63493, 23.9)),
        (-18.159, 3.05, None),
        (-6.991, 1.0, (1.53071, 55.69)),  # 15
        (-16.979, d16, None),
        (INF, 3.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-2")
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
