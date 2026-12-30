"""US10386606B2/embodiment-1: zoom lens, 17 elements, 24.7 to 67.8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d19, d23, d32
    1: (24.7, 2.88, 43.09, 0.836, 13.272, 13.558, 2.547, 5.968, 11.102),
    2: (32.0, 2.88, 35.16, 1.402, 12.789, 7.916, 3.241, 4.456, 18.045),
    3: (67.8, 2.88, 17.44, 30.643, 8.73, 1.4, 2.53, 2.109, 31.678),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.00297e-06, -1.2461e-08, 1.13175e-11, -2.13491e-14),
    9: (0.0, -2.14775e-06, -1.4037e-08, -8.3352e-13, -5.05437e-15),
    15: (0.0, -9.1774e-06, -1.2201e-09, -6.19858e-13, -2.67254e-14),
    16: (0.0, 6.13088e-06, -1.1896e-08, 3.32451e-11, -5.26947e-14),
    20: (0.0, -4.03409e-06, 5.7264e-09, 3.38692e-11, -6.65735e-14),
    21: (0.0, -1.39239e-05, 1.8341e-08, -3.63238e-11, 3.38946e-14),
    29: (0.0, 5.35184e-06, 1.3389e-07, -3.8791e-10, 2.46755e-12),
    30: (0.0, 1.76585e-05, 7.11614e-08, -1.55511e-10, 2.18323e-13),
}  # fmt: skip


def rows(d5, d11, d13, d19, d23, d32):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (369.951, 2.1, (1.84667, 23.79)),  # 1
        (102.245, 5.95, (1.755, 52.33)),
        (1322.049, 0.15, None),
        (65.282, 5.64, (1.7725, 49.61)),
        (171.485, d5, None),  # 5
        (150.264, 1.68, (1.883, 40.81)),
        (20.208, 10.06, None),
        (-70.89, 1.5, (1.7396, 49.1)),
        (70.74, 0.15, None),
        (49.298, 5.56, (1.84667, 23.79)),  # 10
        (-75.71, d11, None),
        (-28.013, 0.9, (1.618, 63.39)),
        (-109.598, d13, None),
        (INF, 1.7, None),  # 14: stop
        (30.688, 9.42, (1.5893, 60.6)),  # 15
        (-38.375, 0.15, None),
        (53.156, 6.62, (1.497, 81.61)),
        (-38.007, 1.25, (1.80518, 25.46)),
        (-1188.191, d19, None),
        (-116.333, 1.3, (1.69012, 52.9)),  # 20
        (27.142, 1.78, None),
        (38.815, 2.4, (1.76182, 26.61)),
        (84.387, d23, None),
        (26.983, 8.51, (1.497, 81.61)),
        (-51.771, 0.15, None),  # 25
        (35.045, 9.82, (1.497, 81.61)),
        (-23.971, 1.3, (1.8045, 39.64)),
        (77.308, 8.02, None),
        (-16.876, 1.77, (1.8047, 40.9)),
        (-36.696, 0.15, None),  # 30
        (200.0, 3.29, (1.92287, 20.88)),
        (-101.48, d32, None),
        (INF, 3.0, (1.5168, 64.2)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10386606B2/embodiment-1")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
