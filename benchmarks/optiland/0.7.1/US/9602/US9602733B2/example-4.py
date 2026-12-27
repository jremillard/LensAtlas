"""US9602733B2/example-4: zoom lens, 9 elements, 14.35 to 40.95 mm, f/3.71 to 5.95. Optiland 0.7.1.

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
    1: (14.35, 3.71, 41.655, 17.85, 3.03, 4.01),
    2: (24.24, 4.54, None, 6.44, 8.01, 5.5),
    3: (40.95, 5.95, None, 0.6, 13.31, 12.98),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.26103e-05, -3.51161e-07, 1.69708e-09),
    3: (0.0, -2.07382e-05, 6.5518e-07, -2.8677e-09),
    7: (0.0, -2.19373e-05, -1.73068e-07, -8.86085e-10),
    12: (0.0, 1.45493e-04, 1.68176e-06, 7.77713e-09),
    16: (0.0, 3.86039e-05, -1.06197e-06, 0.0),
    18: (0.0, -1.2849e-05, -1.43475e-08, 1.77178e-10),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (70.337, 0.8, (1.854, 40.39)),  # 1
        (11.503, 3.5, None),
        (-50.991, 0.5, (1.60875, 59.65)),
        (-3754.01, 0.2, None),
        (16.781, 1.5, (1.94595, 17.98)),  # 5
        (26.49, d6, None),
        (11.217, 2.1, (1.76802, 49.24)),
        (36.463, 1.0, None),
        (INF, 2.01, None),  # 9: stop
        (23.706, 0.6, (1.62477, 30.77)),  # 10
        (6.394, 3.02, (1.497, 81.54)),
        (-1641.6, 0.62, None),
        (59.1, 1.2, (1.75436, 47.95)),
        (-198.035, d14, None),
        (151.484, 0.4, (1.58313, 59.38)),  # 15
        (13.524, d16, None),
        (187.064, 3.3, (1.76802, 49.24)),
        (-37.355, 12.0, None),
        (INF, 3.0, (1.51633, 64.14)),
        (INF, 0.65, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9602733B2/example-4")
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
