"""US10185131B2/example-18: zoom lens, 8 elements, 14.2 to 39.76 mm, f/3.9 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16
    1: (14.2, 3.9, 42.82, 18.37, 13.13, 2.42),
    2: (23.76, 4.8, None, 8.34, 11.43, 10.69),
    3: (39.76, 6.5, None, 1.4, 11.0, 22.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.85248e-05, 3.71782e-07, 0.0),
    4: (0.0, -9.61224e-05, 4.44893e-07, 0.0),
    7: (0.0, -7.20814e-07, 1.26779e-06, 0.0),
    8: (0.0, 1.60731e-04, -1.32113e-06, 0.0),
    10: (0.0, -1.01583e-04, -6.78458e-06, 0.0),
    13: (0.0, -1.14019e-04, 4.12049e-06, -5.09907e-08),
    14: (0.0, -4.00338e-05, 1.82526e-06, -1.56473e-08),
    15: (0.0, 1.94949e-04, 0.0, 0.0),
    16: (0.0, 1.25752e-04, -1.39402e-06, 1.10294e-08),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (21.491, 0.95, (1.72903, 54.04)),  # 1
        (12.0, 7.2, None),
        (-28.891, 1.1, (1.55332, 71.68)),
        (221.973, 1.51, None),
        (34.919, 1.5, (1.94595, 17.98)),  # 5
        (53.053, d6, None),
        (9.583, 3.0, (1.497, 81.61)),
        (-26.491, 0.7, None),
        (INF, 0.7, None),  # 9: stop
        (46.302, 3.0, (1.497, 81.54)),  # 10
        (-10.003, 0.8, (1.85049, 40.21)),
        (20.0, 1.99, None),
        (-30.59, 2.47, (1.77377, 47.17)),
        (-9.892, d14, None),
        (-11.344, 1.0, (1.497, 81.61)),  # 15
        (-50.473, d16, None),
        (INF, 2.6, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-18")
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
