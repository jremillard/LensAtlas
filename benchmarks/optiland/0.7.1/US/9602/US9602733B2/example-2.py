"""US9602733B2/example-2: zoom lens, 7 elements, 12.62 to 36.34 mm, f/3.69 to 6.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (12.62, 3.69, 45.38, 18.62, 1.5, 4.95),
    2: (21.42, 4.77, None, 7.1, 3.81, 9.73),
    3: (36.34, 6.62, None, 0.3, 6.94, 17.83),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-0.997, 3.21631e-05, 0.0),
    5: (0.0, 4.30614e-08, -5.15774e-08),
    6: (0.0, 8.0172e-05, -1.23753e-07),
    11: (0.0, -2.68957e-05, -5.90843e-06),
    12: (0.0, 4.70207e-05, -7.57755e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-4899.806, 1.0, (1.883, 40.76)),  # 1
        (10.31, 4.63, None),
        (20.824, 2.51, (1.92286, 18.9)),
        (43.256, d4, None),
        (12.18, 2.54, (1.7432, 49.34)),  # 5
        (101.992, 1.5, None),
        (INF, 1.75, None),  # 7: stop
        (17.847, 0.8, (1.80518, 25.42)),
        (6.608, 2.8, (1.51823, 58.9)),
        (-24.116, d10, None),  # 10
        (67.284, 0.8, (1.497, 81.61)),
        (10.693, d12, None),
        (-33.128, 2.6, (1.72916, 54.68)),
        (-20.0, 12.34, None),
        (INF, 2.5, (1.51633, 64.14)),  # 15
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9602733B2/example-2")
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
