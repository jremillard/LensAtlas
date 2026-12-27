"""US9823452B2/example-3: zoom lens, 11 elements, 14.29 to 41.15 mm, f/2.9 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d17, d21
    1: (14.29, 2.9, 40.67, 6.54, 11.76, 6.96, 1.0),
    2: (23.37, 3.6, None, 8.06, 4.77, 6.13, 9.21),
    3: (41.15, 4.9, None, 5.11, 1.0, 4.74, 24.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.76209e-05, -4.80755e-07, 1.22796e-09, 0.0),
    4: (0.0, 3.36897e-05, -5.57368e-07, 1.95323e-10, 2.282e-12),
    9: (0.0, -2.29537e-05, -5.48437e-08, 3.3999e-10, 0.0),
    10: (0.225, 1.45533e-05, -9.37758e-08, 4.0051e-10, 0.0),
    20: (0.0, 1.11261e-04, -9.24608e-07, 8.11609e-09, 0.0),
    21: (0.0, 6.21375e-05, -9.20195e-07, 3.7409e-09, 0.0),
}  # fmt: skip


def rows(d6, d8, d17, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (34.37, 1.8, (1.7725, 49.6)),  # 1
        (12.744, 5.6, None),
        (-251.781, 1.5, (1.55332, 71.68)),
        (79.464, 1.0, None),
        (25.856, 2.3, (1.84666, 23.78)),  # 5
        (64.55, d6, None),
        (-16.3, 1.2, (1.816, 46.62)),
        (-32.54, d8, None),
        (19.73, 3.33, (1.72903, 54.04)),
        (-37.03, 1.0, None),  # 10
        (INF, 2.06, None),  # 11: stop
        (36.606, 4.0, (1.497, 81.54)),
        (-16.554, 1.65, (1.90366, 31.32)),
        (-45.819, 2.89, None),
        (47.545, 1.8, (1.91082, 35.25)),  # 15
        (9.909, 4.37, (1.55332, 71.68)),
        (-360.304, d17, None),
        (54.132, 2.5, (1.84666, 23.78)),
        (-57.224, 3.61, None),
        (-12.75, 1.5, (1.59201, 67.02)),  # 20
        (-201.535, d21, None),
        (INF, 2.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9823452B2/example-3")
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
