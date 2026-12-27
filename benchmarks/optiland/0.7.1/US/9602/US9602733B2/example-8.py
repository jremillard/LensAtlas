"""US9602733B2/example-8: zoom lens, 8 elements, 14.35 to 40.95 mm, f/3.64 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (14.35, 3.64, 41.735, 18.64, 3.0, 3.98),
    2: (24.24, 4.45, None, 6.68, 8.22, 5.5),
    3: (40.95, 5.82, None, 0.6, 13.56, 13.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -8.79338e-06, 1.12267e-07, -2.28492e-10),
    2: (0.0, -5.83277e-05, -1.21262e-07, -1.06113e-09),
    5: (0.0, -3.81693e-05, 3.12995e-07, -1.11374e-08),
    10: (0.0, 7.12148e-05, 2.74101e-06, -6.4745e-08),
    14: (0.0, 5.78771e-05, -9.50629e-07, 0.0),
    16: (0.0, -5.55119e-06, -1.9714e-08, 2.17516e-10),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-151.957, 0.8, (1.854, 40.39)),  # 1
        (12.201, 3.5, None),
        (20.576, 1.5, (1.94595, 17.98)),
        (41.055, d4, None),
        (10.726, 2.0, (1.76802, 49.24)),  # 5
        (43.535, 1.0, None),
        (INF, 2.01, None),  # 7: stop
        (23.264, 0.6, (1.8, 29.84)),
        (6.088, 3.01, (1.58313, 59.38)),
        (61.543, 0.6, None),  # 10
        (45.294, 1.2, (1.7725, 49.6)),
        (-216.005, d12, None),
        (1674.858, 0.4, (1.58313, 59.38)),
        (16.209, d14, None),
        (-401.569, 3.3, (1.76802, 49.24)),  # 15
        (-27.388, 12.0, None),
        (INF, 3.0, (1.51633, 64.14)),
        (INF, 0.65, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9602733B2/example-8")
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
