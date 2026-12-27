"""US9588324B2/example-8: zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d7, d9, d18, d22
    1: (12.4, 1.8, 45.89, 0.5, 3.5, 13.21, 5.99, 0.5),
    2: (21.04, 2.2, None, 7.93, 4.31, 6.29, 3.18, 9.04),
    3: (35.71, 2.42, None, 12.44, 3.5, 0.85, 1.86, 20.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 3.39711e-05, -1.17508e-07, 1.57393e-10),
    5: (0.0, 5.97555e-06, 1.30513e-07, 0.0),
    6: (0.0, -3.25517e-06, -6.64755e-09, 3.15978e-10),
    7: (0.0, -9.90464e-06, -6.8072e-08, 0.0),
    8: (0.0, 1.28033e-05, 6.52437e-08, 0.0),
    11: (0.0, -1.22332e-05, 8.69958e-09, 7.15023e-12),
    12: (0.0, 2.27748e-05, -2.40824e-08, 0.0),
    18: (0.0, 1.02765e-04, -2.95451e-08, 2.16311e-09),
    22: (0.0, -5.61994e-05, 7.26066e-08, 0.0),
}  # fmt: skip


def rows(d3, d7, d9, d18, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (46.908, 1.2, (1.92286, 20.88)),  # 1
        (43.931, 4.48, (1.72916, 54.68)),
        (642.947, d3, None),
        (-118.552, 0.7, (1.85135, 40.1)),
        (13.345, 6.37, None),  # 5
        (113.708, 2.56, (2.0017, 20.6)),
        (-51.181, d7, None),
        (-18.25, 1.11, (1.85135, 40.1)),
        (-60.808, d9, None),
        (INF, 1.2, None),  # 10: stop
        (18.951, 6.62, (1.7432, 49.34)),
        (-50.87, 3.85, None),
        (27.994, 6.42, (1.59201, 67.02)),
        (-14.905, 0.7, (1.92286, 20.88)),
        (-69.043, 1.86, None),  # 15
        (-78.909, 0.7, (1.85135, 40.1)),
        (14.281, 6.36, (1.58313, 59.38)),
        (-18.294, d18, None),
        (-66.732, 3.55, (1.94595, 17.98)),
        (-18.436, 0.81, None),  # 20
        (-15.123, 0.8, (1.85135, 40.1)),
        (-179.93, d22, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-8")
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
