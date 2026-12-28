"""US7006302B2/example-2: zoom lens, 8 elements, 39.316 to 144.834 mm, f/6.08 to 13.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d13, d17
    1: (39.316, 6.08, 28.183, 2.84, 11.33, 7.92),
    2: (101.889, 10.19, 11.655, 13.62, 4.11, 32.24),
    3: (144.834, 13.35, 8.31, 15.87, 2.22, 48.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.7411e-04, 1.39568e-06, 4.03763e-08, -2.23921e-09),
    11: (0.0, 2.62578e-04, -1.36142e-08, 8.34257e-08, -1.93909e-09),
    14: (0.0, 3.50621e-04, -5.63426e-06, 5.37895e-08, -1.0554e-10),
    15: (0.0, 2.02303e-04, -4.5568e-06, 2.86169e-08, -1.31936e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (16.918, 1.1, (1.84666, 23.78)),  # 1
        (13.132, 0.2, None),
        (13.355, 3.51, (1.497, 81.54)),
        (132.316, d4, None),
        (-17.623, 0.9, (1.7859, 44.2)),  # 5
        (11.833, 2.84, (1.62004, 36.26)),
        (-15.558, 0.9, None),
        (INF, 3.56, None),  # 8: stop
        (INF, 3.45, None),
        (-81.815, 1.71, (1.52542, 55.78)),  # 10
        (-48.532, 2.37, None),
        (27.445, 3.85, (1.48749, 70.23)),
        (-21.433, d13, None),
        (-11.632, 2.19, (1.52542, 55.78)),
        (-12.926, 0.65, None),  # 15
        (-12.196, 1.5, (1.7725, 49.6)),
        (381.564, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-2")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
