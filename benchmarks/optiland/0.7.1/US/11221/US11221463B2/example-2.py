"""US11221463B2/example-2: zoom lens, 13 elements, 8.16 to 24.64 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19
    1: (8.16, 4.08, 57.54, 25.19, 23.6, 1.0),
    2: (14.18, 4.08, None, 7.89, 13.6, 14.97),
    3: (24.64, 4.08, None, 0.3, 5.62, 37.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.25658e-05, -2.18345e-07, 4.95599e-10, -7.55349e-13),
    4: (-0.807, -1.11768e-06, -2.32798e-07, 1.96365e-14, 1.86656e-12),
    8: (0.0, -7.63903e-06, 8.93104e-08, 2.07003e-12, 0.0),
    9: (0.0, -1.4548e-07, 9.2358e-08, -5.38169e-14, 0.0),
    11: (0.0, -3.53872e-06, 2.85781e-08, -9.97145e-11, 0.0),
    12: (0.0, 2.30938e-05, -8.86219e-09, -1.56344e-10, 0.0),
    20: (0.0, 2.45361e-05, 9.02847e-09, 7.6162e-12, 0.0),
    21: (0.0, 5.41154e-05, -4.72043e-08, -1.01267e-11, 0.0),
}  # fmt: skip


def rows(d7, d9, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (96.531, 2.4, (1.7725, 49.6)),  # 1
        (16.78, 1.91, None),
        (16.914, 2.5, (1.7432, 49.34)),
        (10.682, 13.53, None),
        (-27.892, 1.8, (1.437, 95.1)),  # 5
        (44.851, 5.42, (1.90043, 37.37)),
        (-173.134, d7, None),
        (39.925, 2.93, (1.55332, 71.68)),
        (186.546, d9, None),
        (INF, 1.3, None),  # 10: stop
        (18.195, 6.59, (1.497, 81.54)),
        (-59.178, 2.63, None),
        (18.193, 2.17, (1.437, 95.1)),
        (163.829, 1.0, (1.816, 46.62)),
        (17.343, 1.34, None),  # 15
        (56.94, 5.25, (1.497, 81.61)),
        (-11.704, 0.9, (1.816, 46.62)),
        (25.447, 2.92, (1.54072, 47.23)),
        (-15.475, d19, None),
        (56.451, 4.8, (1.4971, 81.56)),  # 20
        (-34.288, 1.0, None),
        (-39.292, 1.5, (2.001, 29.13)),
        (-73.259, 15.57, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-2")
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
