"""US12574644B2/example-10: zoom lens, 15 elements, 20.61 to 67.93 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d20, d22, d26, d28
    1: (20.61, 4.12, 43.875, 0.8, 20.21, 4.02, 2.29, 9.68, 15.51),
    2: (35.93, 4.12, 31.045, 14.71, 8.56, 3.54, 3.14, 9.31, 25.53),
    3: (67.93, 4.12, 17.655, 35.35, 2.0, 1.2, 2.3, 12.5, 39.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.25668e-06, -9.62733e-08, 3.43699e-10, 0.0),
    7: (0.0, 1.11747e-07, -9.51503e-08, 3.08546e-10, 0.0),
    13: (0.0, -1.20206e-05, -6.78434e-09, 5.05074e-11, 0.0),
    14: (0.0, 1.68789e-05, -1.29804e-08, 2.00819e-10, -3.66149e-13),
    21: (0.0, -1.61288e-05, -4.50657e-08, 2.85993e-11, 0.0),
    22: (0.0, 3.40694e-05, -5.33512e-08, 9.10212e-12, 0.0),
    25: (0.0, 1.73831e-05, -8.90958e-08, -1.9876e-10, 0.0),
    26: (0.0, 2.15253e-05, -1.4272e-08, -3.6906e-10, 0.0),
}  # fmt: skip


def rows(d3, d11, d20, d22, d26, d28):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (78.067, 1.7, (1.86966, 20)),  # 1
        (57.117, 7.0, (1.72916, 54.7)),
        (380.913, d3, None),
        (67.046, 1.3, (1.95375, 32.3)),
        (14.241, 8.09, None),  # 5
        (-40.993, 1.0, (1.76802, 49.2)),
        (91.614, 0.33, None),
        (37.96, 4.52, (1.85451, 25.2)),
        (-42.27, 1.21, None),
        (-23.829, 1.0, (1.497, 81.6)),  # 10
        (-111.397, d11, None),
        (INF, 3.64, None),  # 12: stop
        (23.381, 6.7, (1.63858, 55.2)),
        (-33.091, 0.2, None),
        (-273.257, 6.48, (1.497, 81.6)),  # 15
        (-15.516, 1.0, (1.95375, 32.3)),
        (-20.78, 0.2, None),
        (-30.314, 1.0, (1.8061, 40.7)),
        (20.81, 3.23, (1.497, 81.6)),
        (81.327, d20, None),  # 20
        (27.102, 6.27, (1.4971, 81.6)),
        (-19.31, d22, None),
        (-65.562, 2.35, (1.64769, 33.8)),
        (-32.528, 0.51, None),
        (-56.954, 1.8, (1.76802, 49.2)),  # 25
        (45.51, d26, None),
        (-22.834, 1.0, (1.59349, 67)),
        (-48.914, d28, None),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12574644B2/example-10")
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
