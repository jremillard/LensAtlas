"""US10809505B2/example-17: zoom lens, 9 elements, 3.53 to 12.35 mm, f/1.65 to 2.51. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16
    1: (3.53, 1.65, 68.055, 28.97, 2.2, 3.71),
    2: (6.6, 1.98, None, 11.94, 5.14, 4.61),
    3: (12.35, 2.51, None, 1.8, 12.55, 3.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.018, -8.48629e-05, -1.71721e-07, -1.97461e-09),
    9: (0.0, 1.33316e-04, -6.84529e-07, 3.67882e-09),
    15: (0.0, -4.74867e-04, 1.57328e-05, 0.0),
    16: (0.0, -6.73925e-04, 6.95273e-06, 0.0),
    17: (0.0, 1.23354e-03, -3.93936e-05, 0.0),
    18: (0.0, 2.38248e-03, -3.43955e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (48.096, 1.2, (1.816, 46.62)),  # 1
        (8.647, 7.43, None),
        (-24.656, 1.0, (1.6516, 58.55)),
        (23.886, 1.5, None),
        (21.753, 2.5, (1.89286, 20.36)),  # 5
        (66.058, d6, None),
        (INF, 0.5, None),  # 7: stop
        (10.714, 3.49, (1.7432, 49.34)),
        (-33.29, 1.77, None),
        (43.748, 0.8, (2.001, 29.13)),  # 10
        (7.777, 4.36, (1.43875, 94.66)),
        (-16.171, 0.5, None),
        (112.239, 1.4, (1.497, 81.61)),
        (-24.059, d14, None),
        (-48.489, 0.8, (1.53071, 55.69)),  # 15
        (12.93, d16, None),
        (156.323, 1.5, (1.53071, 55.69)),
        (-11.015, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-17")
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
