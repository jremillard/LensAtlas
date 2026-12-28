"""US12782682B2/example-5: zoom lens, 14 elements, 16.15 to 27.16 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19, d22, d26, d27
    1: (16.15, 2.91, 51.925, 14.53, 13.59, 2.5, 2.58, 20.28, -0.014348),
    2: (19.46, 2.91, 47.69, 8.96, 10.07, 3.2, 2.86, 22.82, -0.036306),
    3: (27.16, 2.91, 38.5, 2.47, 3.26, 4.99, 3.26, 27.44, -0.069647),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.955177, 1.82656e-05, -1.544e-08, 1.75241e-10, -3.82009e-13, 0.0),
    10: (0.0, -4.02612e-05, 8.20288e-09, 1.86866e-10, 7.30541e-12, -2.92094e-14),
    11: (0.0, -3.39303e-05, 2.36973e-08, 7.24092e-10, 0.0, 0.0),
    18: (0.0, -1.85135e-05, 1.90528e-08, 7.78598e-12, 0.0, 0.0),
    19: (0.0, 1.03979e-05, -6.05762e-08, 6.54734e-10, -6.41718e-12, 1.69993e-14),
    25: (0.0, -1.38512e-05, 2.1689e-07, -9.98232e-10, 1.26607e-12, 0.0),
    26: (0.0, 6.46925e-06, 1.78708e-07, -3.67381e-10, -1.74492e-12, 5.92223e-15),
}  # fmt: skip


def rows(d7, d9, d19, d22, d26, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (93.257, 1.4, (1.7676, 48.5)),  # 1
        (16.961, 0.2, (1.5392, 41.2)),
        (13.123, 10.23, None),
        (420.458, 1.3, (1.49845, 81.6)),
        (23.062, 0.3, None),  # 5
        (23.344, 4.47, (1.79535, 28.4)),
        (52.437, d7, None),
        (28.459, 2.04, (1.59666, 35.4)),
        (49.133, d9, None),
        (444.893, 3.11, (1.77173, 49.2)),  # 10
        (-93.671, 0.33, None),
        (-13079.093, 7.62, (1.48914, 70.4)),
        (380.047, 3.0, None),
        (INF, 2.0, None),  # 14: stop
        (22.868, 1.0, (2.00912, 29.1)),  # 15
        (14.069, 6.41, (1.49845, 81.6)),
        (-329.638, 1.19, None),
        (29.873, 6.64, (1.49856, 81.6)),
        (-22.949, d19, None),
        (-58.208, 3.28, (1.95825, 18)),  # 20
        (-20.03, 1.0, (1.75453, 35.3)),
        (19.977, d22, None),
        (24.912, 7.96, (1.4381, 95.1)),
        (-27.915, 0.84, None),
        (-226.716, 1.2, (1.85639, 40.1)),  # 25
        (57.933, d26, None),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12782682B2/example-5")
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
