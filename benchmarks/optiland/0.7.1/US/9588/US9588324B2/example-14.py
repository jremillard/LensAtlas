"""US9588324B2/example-14: zoom lens, 14 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d3, d8, d12, d21, d25
    1: (12.4, 1.8, 45.89, 0.5, 8.0, 9.07, 1.27, 10.0),
    2: (21.04, 2.2, None, 8.97, 4.78, 4.61, 1.11, 16.23),
    3: (35.71, 2.42, None, 16.64, 3.5, 0.85, 0.5, 25.87),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.48792e-05, -1.30631e-08, -3.69361e-11),
    5: (0.0, -7.2473e-06, 1.0372e-07, 0.0),
    9: (0.0, -4.15466e-06, 1.45187e-08, 0.0),
    14: (0.0, -1.00368e-05, 1.36206e-09, 6.60413e-11),
    15: (0.0, 3.34876e-05, -2.98206e-08, 0.0),
    21: (0.0, 1.58836e-04, -4.7586e-07, 4.52794e-09),
    24: (0.0, -8.26162e-05, -2.59457e-07, 0.0),
    25: (0.0, -1.24181e-04, 2.75686e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d12, d21, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (41.908, 1.2, (1.92286, 20.88)),  # 1
        (31.848, 6.19, (1.72916, 54.68)),
        (264.433, d3, None),
        (286.522, 0.7, (1.85135, 40.1)),
        (12.657, 5.86, None),  # 5
        (-59.905, 0.7, (1.83481, 42.71)),
        (33.678, 2.46, (1.94595, 17.98)),
        (-82.685, d8, None),
        (-17.0, 0.7, (1.85135, 40.1)),
        (-86.064, 0.5, None),  # 10
        (116.906, 1.56, (1.90366, 31.32)),
        (-73.18, d12, None),
        (INF, 1.2, None),  # 13: stop
        (18.074, 6.66, (1.7432, 49.34)),
        (-43.085, 2.36, None),  # 15
        (31.719, 5.36, (1.58313, 59.38)),
        (-17.702, 0.7, (1.92286, 20.88)),
        (263.171, 0.58, None),
        (-173.828, 0.7, (1.85135, 40.1)),
        (27.138, 6.81, (1.58313, 59.38)),  # 20
        (-15.157, d21, None),
        (-34.349, 4.6, (1.94595, 17.98)),
        (-20.534, 1.01, None),
        (-22.657, 0.8, (1.85135, 40.1)),
        (327.601, d25, None),  # 25
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-14")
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
