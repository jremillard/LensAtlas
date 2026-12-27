"""US8810916B2/example-6: zoom lens, 10 elements, 8.75 to 70.01 mm, f/4.61 to 6.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (8.75, 4.61, 35.345, 0.32, 8.22, 5.61, 1.74, 2.17),
    2: (23.47, 5.77, None, 8.0, 3.12, 3.75, 9.05, 2.57),
    3: (70.01, 6.89, None, 16.69, 0.53, 0.32, 12.22, 3.27),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 5.18448e-06, 0.0),
    10: (-0.519, -1.61816e-04, 0.0),
    12: (0.0, -3.08602e-04, 1.32629e-06),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (19.922, 0.69, (1.92286, 20.88)),  # 1
        (13.641, 1.85, (1.7432, 49.34)),
        (675.228, d3, None),
        (59.183, 0.63, (1.883, 40.76)),
        (7.791, 1.67, None),  # 5
        (-13.284, 0.63, (1.788, 47.37)),
        (5.291, 1.56, (1.84666, 23.78)),
        (20.508, d8, None),
        (INF, 0.63, None),  # 9: stop
        (10.563, 1.14, (1.58313, 59.38)),  # 10
        (-88.837, d11, None),
        (22.912, 2.79, (1.497, 81.54)),
        (-5.799, 0.63, (1.883, 40.76)),
        (-8.08, d14, None),
        (76.938, 0.63, (1.92286, 20.88)),  # 15
        (10.966, d16, None),
        (21.041, 1.56, (1.75211, 25.05)),
        (-53.913, 15.64, None),
        (INF, 1.13, (1.51633, 64.14)),
        (INF, 1.18, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8810916B2/example-6")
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
