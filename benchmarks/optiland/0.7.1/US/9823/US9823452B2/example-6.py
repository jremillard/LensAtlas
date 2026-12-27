"""US9823452B2/example-6: zoom lens, 10 elements, 14.34 to 41.27 mm, f/2.9 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d16, d20
    1: (14.34, 2.9, 40.45, 6.5, 13.05, 3.79, 5.89),
    2: (24.04, 3.5, None, 9.0, 4.82, 3.86, 14.58),
    3: (41.27, 4.9, None, 5.1, 1.0, 3.35, 28.96),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.42284e-05, 0.0, 0.0),
    4: (0.0, -7.77258e-05, -8.33187e-08, 0.0),
    9: (0.0, -3.85571e-05, -6.46107e-08, -3.72144e-10),
    10: (0.225, 3.04551e-05, -3.1916e-08, 3.59046e-10),
    19: (0.0, -7.60348e-05, 1.75366e-06, 0.0),
    20: (0.0, -8.01999e-05, 1.29455e-06, -1.02918e-08),
}  # fmt: skip


def rows(d6, d8, d16, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (30.067, 1.8, (1.7725, 49.6)),  # 1
        (12.6, 7.0, None),
        (-108.026, 1.5, (1.55332, 71.68)),
        (57.743, 1.0, None),
        (54.274, 2.3, (1.84666, 23.78)),  # 5
        (-102.209, d6, None),
        (-16.415, 1.2, (1.883, 40.76)),
        (-30.815, d8, None),
        (12.026, 4.3, (1.59282, 68.63)),
        (-42.78, 1.21, None),  # 10
        (INF, 3.02, None),  # 11: stop
        (30.924, 3.27, (1.497, 81.54)),
        (-10.731, 1.0, (1.90366, 31.32)),
        (167.798, 1.0, None),
        (50.33, 1.7, (1.65844, 50.88)),  # 15
        (-456.178, d16, None),
        (120.257, 3.2, (1.84666, 23.78)),
        (-36.841, 3.59, None),
        (-8.537, 1.5, (1.59201, 67.02)),
        (-25.34, d20, None),  # 20
        (INF, 2.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9823452B2/example-6")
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
