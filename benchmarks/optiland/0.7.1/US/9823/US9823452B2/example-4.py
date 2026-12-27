"""US9823452B2/example-4: zoom lens, 11 elements, 14.28 to 41.16 mm, f/3.5 to 5.3. Optiland 0.7.1.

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
    1: (14.28, 3.5, 40.8, 8.14, 14.03, 7.51, 1.3),
    2: (24.26, 4.0, None, 7.37, 5.67, 6.41, 9.75),
    3: (41.16, 5.3, None, 6.19, 1.0, 4.44, 24.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.29554e-04, -6.46568e-07, 1.33383e-09, 0.0),
    4: (0.0, 1.11794e-04, -7.06399e-07, 4.24412e-10, -1.26386e-12),
    9: (0.0, -1.44277e-05, -8.62921e-08, 1.95201e-10, 0.0),
    10: (0.225, 1.32966e-05, -1.06036e-07, 2.60465e-10, 0.0),
    20: (0.0, 1.25647e-04, -1.17364e-06, 1.2415e-08, 0.0),
    21: (0.0, 6.95078e-05, -1.11626e-06, 6.08212e-09, 0.0),
}  # fmt: skip


def rows(d6, d8, d17, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (39.337, 1.8, (1.7725, 49.6)),  # 1
        (12.85, 5.0, None),
        (-251.781, 1.5, (1.55332, 71.68)),
        (79.464, 1.0, None),
        (19.094, 2.3, (1.84666, 23.78)),  # 5
        (32.978, d6, None),
        (-17.67, 1.2, (1.816, 46.62)),
        (-28.232, d8, None),
        (19.73, 2.99, (1.72903, 54.04)),
        (-43.582, 1.0, None),  # 10
        (INF, 1.58, None),  # 11: stop
        (33.023, 4.0, (1.497, 81.54)),
        (-16.554, 3.17, (1.90366, 31.32)),
        (-45.819, 2.57, None),
        (59.459, 1.28, (1.91082, 35.25)),  # 15
        (9.909, 4.37, (1.55332, 71.68)),
        (-240.472, d17, None),
        (93.686, 2.5, (1.84666, 23.78)),
        (-37.462, 3.27, None),
        (-12.07, 1.5, (1.59201, 67.02)),  # 20
        (-201.535, d21, None),
        (INF, 2.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9823452B2/example-4")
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
