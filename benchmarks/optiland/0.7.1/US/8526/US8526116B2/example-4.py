"""US8526116B2/example-4: zoom lens, 11 elements, 4.99 to 48.08 mm, f/3.94 to 6.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d14, d15, d20, d22
    1: (4.99, 3.94, 0.5, 13.65, 5.55, 9.12, 1.18),
    2: (14.54, 6.11, 6.7, 7.45, 1.5, 11.03, 3.32),
    3: (48.08, 6.81, 13.38, 0.78, 0.93, 3.86, 11.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -6.73485e-05, -1.91241e-07, 6.59739e-09, -4.51795e-11),
    6: (0.0, -8.11814e-06, -2.3324e-07, 3.97526e-09, -1.65226e-11),
    9: (0.0, -3.02998e-04, -1.17258e-05, 3.33223e-07, 5.63001e-10),
    10: (0.0, -1.17291e-03, -6.32284e-05, -2.08134e-06, -2.77928e-07),
    16: (0.0, -4.54822e-04, -1.39454e-05, -9.72912e-07, -4.50729e-08),
    17: (0.0, -1.77671e-04, -1.7884e-05, -2.4505e-06, 5.39837e-08),
    20: (0.0, 5.29117e-04, 8.02554e-06, 4.10645e-06, -1.95603e-07),
    23: (0.0, -6.6286e-04, 1.10689e-04, -8.48041e-06, 1.69964e-07),
    24: (0.0, -1.16707e-05, 1.86095e-04, -1.39048e-05, 2.82049e-07),
}  # fmt: skip


def rows(d8, d14, d15, d20, d22):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (-35.64, 0.6, (1.91082, 35.25)),  # 1
        (26.599, 1.3, None),
        (INF, 12.5, (1.90366, 31.32)),
        (INF, 0.2, None),
        (34.287, 2.57, (1.4971, 81.56)),  # 5
        (-17.495, 0.2, None),
        (13.04, 2.21, (1.497, 81.61)),
        (-358.603, d8, None),
        (23.806, 0.45, (1.8061, 40.88)),
        (4.014, 2.69, None),  # 10
        (-7.645, 0.4, (1.7725, 49.6)),
        (-21.35, 0.2, None),
        (21.001, 1.29, (1.92286, 20.88)),
        (-29.482, d14, None),
        (INF, d15, None),  # 15: stop
        (6.45, 3.02, (1.58313, 59.38)),
        (-39.0, 1.73, None),
        (284.896, 0.5, (1.91082, 35.25)),
        (5.213, 2.49, (1.4971, 81.56)),
        (-9.795, d20, None),  # 20
        (-11.803, 0.4, (1.883, 40.76)),
        (32.483, d22, None),
        (30.0, 2.33, (1.53071, 55.69)),
        (-8.37, 0.6, None),
        (INF, 0.3, (1.51633, 64.14)),  # 25
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8526116B2/example-4")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
