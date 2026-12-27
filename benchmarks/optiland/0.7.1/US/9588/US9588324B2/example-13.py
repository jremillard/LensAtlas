"""US9588324B2/example-13: zoom lens, 12 elements, 14.4 to 41.47 mm, f/3.63 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d20, d22
    1: (14.4, 3.63, 39.65, 0.5, 4.06, 10.35, 8.99, 0.5),
    2: (24.1, 4.6, None, 2.46, 4.85, 4.95, 8.56, 6.56),
    3: (41.47, 5.78, None, 3.65, 5.7, 1.5, 8.09, 17.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.86787e-05, 6.42771e-07, 1.41627e-10, 0.0),
    7: (0.0, -3.62299e-05, 5.99754e-07, 0.0, 0.0),
    10: (0.0, -8.77871e-06, 1.62821e-07, 0.0, 0.0),
    18: (0.0, -4.75946e-05, 5.716e-07, -1.3768e-08, 8.46515e-10),
}  # fmt: skip


def rows(d3, d9, d11, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (105.621, 0.7, (1.94595, 17.98)),  # 1
        (28.115, 3.88, (1.72916, 54.68)),
        (-111.239, d3, None),
        (-91.283, 0.7, (1.91082, 35.25)),
        (15.638, 4.06, None),  # 5
        (222.881, 0.7, (1.8061, 40.92)),
        (41.464, 0.5, None),
        (21.455, 3.92, (1.92286, 20.88)),
        (-45.762, d9, None),
        (-18.557, 0.9, (1.7432, 49.34)),  # 10
        (297.27, d11, None),
        (14.303, 2.38, (1.55332, 71.68)),
        (-46.278, 0.5, None),
        (13.467, 2.65, (1.497, 81.61)),
        (-21.031, 0.7, (1.90366, 31.32)),  # 15
        (79.439, 1.0, None),
        (INF, 3.12, None),  # 17: stop
        (21.799, 4.5, (1.58313, 59.38)),
        (-8.227, 1.2, (1.804, 46.57)),
        (-47.738, d20, None),  # 20
        (-7.628, 0.7, (1.72916, 54.68)),
        (-17.465, d22, None),
        (INF, 3.5, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-13")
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
