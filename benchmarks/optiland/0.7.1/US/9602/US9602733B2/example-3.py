"""US9602733B2/example-3: zoom lens, 7 elements, 12.62 to 36.34 mm, f/3.79 to 6.79. Optiland 0.7.1.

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
    1: (12.62, 3.79, 45.195, 21.53, 2.12, 4.94),
    2: (21.41, 4.89, None, 8.08, 5.14, 10.0),
    3: (36.34, 6.79, None, 0.3, 9.04, 19.24),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.996, 2.27255e-05, 0.0, 0.0),
    5: (0.0, -3.99721e-06, 0.0, 0.0),
    6: (0.0, 5.6934e-05, 0.0, 0.0),
    12: (0.0, 3.98988e-05, -9.37734e-07, -7.70573e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (552.578, 1.0, (1.883, 40.76)),  # 1
        (10.779, 5.61, None),
        (24.113, 3.2, (1.92286, 18.9)),
        (55.21, d4, None),
        (13.515, 3.42, (1.7432, 49.34)),  # 5
        (126.166, 1.5, None),
        (INF, 2.27, None),  # 7: stop
        (22.477, 0.8, (1.80518, 25.42)),
        (7.324, 3.33, (1.51823, 58.9)),
        (-22.64, d10, None),  # 10
        (-60.815, 0.8, (1.497, 81.61)),
        (14.816, d12, None),
        (80.719, 3.5, (1.72916, 54.68)),
        (-49.232, 12.34, None),
        (INF, 2.5, (1.51633, 64.14)),  # 15
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9602733B2/example-3")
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
