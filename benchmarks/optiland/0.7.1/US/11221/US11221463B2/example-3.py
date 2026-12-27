"""US11221463B2/example-3: zoom lens, 14 elements, 8.16 to 24.51 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d11, d21
    1: (8.16, 4.08, 57.81, 25.82, 25.29, 1.0),
    2: (14.14, 4.08, None, 9.46, 14.84, 15.23),
    3: (24.51, 4.08, None, 2.74, 5.89, 38.22),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.2818e-06, -1.90319e-09, 0.0),
    4: (-0.913, -8.67631e-06, -9.78077e-09, 0.0),
    10: (0.0, -1.5019e-05, -2.02268e-08, 0.0),
    11: (0.0, -4.83256e-06, 1.48086e-08, 0.0),
    13: (0.0, -9.32952e-06, 2.52688e-08, -1.96681e-10),
    14: (0.0, 1.94094e-05, -1.35639e-08, -5.15177e-10),
    22: (0.0, 9.53741e-07, -8.54316e-09, 0.0),
    23: (0.0, -2.3545e-06, -5.04363e-08, 0.0),
}  # fmt: skip


def rows(d9, d11, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (72.184, 2.0, (1.816, 46.62)),  # 1
        (24.522, 2.21, None),
        (26.943, 2.06, (1.6968, 55.46)),
        (14.294, 10.84, None),
        (98.157, 2.06, (1.437, 95.1)),  # 5
        (26.568, 8.58, None),
        (-28.232, 0.96, (1.437, 95.1)),
        (524.943, 3.97, (2.0033, 28.27)),
        (-72.271, d9, None),
        (19.531, 2.13, (1.55332, 71.68)),  # 10
        (26.837, d11, None),
        (INF, 1.3, None),  # 12: stop
        (15.329, 6.61, (1.497, 81.54)),
        (-97.721, 3.98, None),
        (18.982, 1.91, (1.437, 95.1)),  # 15
        (256.693, 1.0, (1.816, 46.62)),
        (17.092, 0.96, None),
        (39.264, 4.05, (1.497, 81.61)),
        (-9.544, 0.9, (1.816, 46.62)),
        (22.887, 3.0, (1.54072, 47.23)),  # 20
        (-14.758, d21, None),
        (34.698, 4.8, (1.4971, 81.56)),
        (-224.249, 1.87, None),
        (-28.924, 1.5, (2.001, 29.13)),
        (-36.179, 15.6, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-3")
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
