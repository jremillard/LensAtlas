"""US9588324B2/example-10: zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d18, d22
    1: (12.4, 1.8, 45.885, 0.5, 4.09, 8.58, 6.18, 0.5),
    2: (21.04, 2.2, None, 8.82, 3.9, 4.32, 3.84, 7.72),
    3: (35.71, 2.42, None, 12.44, 3.5, 0.85, 1.04, 20.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 6.55986e-06, -8.11138e-09, -4.75807e-11),
    5: (0.0, -5.19027e-06, 4.10342e-08, 0.0),
    9: (0.0, 1.81775e-05, 8.44383e-08, 0.0),
    12: (0.0, -1.23181e-05, 3.2005e-08, -9.59551e-12),
    13: (0.0, 3.06649e-05, -3.23801e-08, 0.0),
    17: (0.0, -1.31977e-05, -9.89665e-08, 0.0),
    18: (0.0, 1.01527e-04, -8.28177e-08, 2.6768e-09),
    22: (0.0, -3.40514e-05, 8.3522e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d18, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (38.843, 1.2, (1.92286, 20.88)),  # 1
        (27.649, 6.73, (1.72916, 54.68)),
        (224.046, d3, None),
        (102.187, 0.7, (1.85135, 40.1)),
        (11.666, 5.31, None),  # 5
        (557.012, 0.7, (1.85135, 40.1)),
        (19.42, 2.94, (1.94595, 17.98)),
        (-479.574, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-32.293, d10, None),  # 10
        (INF, 1.2, None),  # 11: stop
        (19.204, 6.9, (1.7432, 49.34)),
        (-35.869, 1.61, None),
        (29.056, 6.22, (1.61772, 49.81)),
        (-15.477, 0.7, (1.92286, 20.88)),  # 15
        (64.476, 3.2, None),
        (124.43, 4.11, (1.53071, 55.69)),
        (-18.09, d18, None),
        (-46.065, 3.5, (1.92286, 20.88)),
        (-20.92, 2.98, None),  # 20
        (-17.617, 0.8, (1.85135, 40.1)),
        (2147.238, d22, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-10")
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
