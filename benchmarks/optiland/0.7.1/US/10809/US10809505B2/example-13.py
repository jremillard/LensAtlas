"""US10809505B2/example-13: zoom lens, 9 elements, 3.43 to 15.43 mm, f/2.25 to 4.25. Optiland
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
    1: (3.43, 2.25, 75.445, 26.52, 2.4, 3.8),
    2: (7.35, 3.14, None, 11.48, 3.74, 8.4),
    3: (15.43, 4.25, None, 1.5, 11.69, 7.15),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0, -6.97907e-05, 5.82419e-07),
    9: (0.0, 2.51575e-04, 8.13644e-07),
    15: (0.0, -5.10191e-04, 1.93625e-05),
    16: (0.0, -2.47563e-04, 2.06916e-05),
    17: (0.0, 1.4497e-04, 2.8655e-05),
    18: (0.0, 8.43482e-04, 2.88486e-05),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (53.695, 1.2, (1.883, 40.76)),  # 1
        (10.937, 6.07, None),
        (-25.633, 1.0, (1.72916, 54.68)),
        (13.233, 2.0, None),
        (21.989, 3.0, (1.92286, 18.9)),  # 5
        (111.962, d6, None),
        (INF, 0.5, None),  # 7: stop
        (8.61, 2.06, (1.7432, 49.34)),
        (-718.906, 0.5, None),
        (50.0, 1.23, (1.762, 40.1)),  # 10
        (-40.515, 0.5, None),
        (95.054, 0.8, (1.90366, 31.32)),
        (5.527, 3.71, (1.497, 81.61)),
        (-12.217, d14, None),
        (-53.02, 0.8, (1.53071, 55.69)),  # 15
        (10.247, d16, None),
        (-51.479, 1.91, (1.53071, 55.69)),
        (-8.306, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-13")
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
