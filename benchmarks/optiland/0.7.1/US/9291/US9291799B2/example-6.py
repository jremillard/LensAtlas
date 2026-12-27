"""US9291799B2/example-6: zoom lens, 9 elements, 3.43 to 9.78 mm, f/2.43 to 4.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d18
    1: (3.43, 2.43, 7.29, 2.05, 1.19),
    2: (5.78, 3.45, 4.16, 0.9, 5.47),
    3: (9.78, 4.66, 0.75, 2.29, 7.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.00933e-04, -2.55067e-05, 0.0, 0.0),
    2: (-0.352, -4.77492e-04, 5.75994e-05, -1.10487e-05, 0.0),
    8: (-2.27, 2.92448e-03, -2.02194e-04, 2.17785e-05, -1.32814e-06),
    9: (5.0, 2.6855e-04, -1.27727e-04, 2.3853e-05, -1.78412e-06),
    13: (0.0, 6.36307e-04, 4.47535e-04, 0.0, 0.0),
    14: (-1.519, 2.04355e-03, 4.78766e-04, 0.0, 0.0),
    15: (0.0, 1.61081e-03, 3.75675e-04, 0.0, 0.0),
    16: (0.0, 4.68874e-03, 6.83603e-04, 0.0, 0.0),
    17: (0.0, 5.92913e-03, 9.28635e-04, 0.0, 0.0),
    18: (0.0, 1.24836e-03, 2.11112e-04, 2.8428e-05, 0.0),
    19: (0.0, -1.72135e-04, -1e-04, 5.71199e-05, 0.0),
    20: (0.0, -1.40792e-04, 1e-04, 6.54713e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-293.426, 0.4, (1.7432, 49.29)),  # 1
        (3.527, 1.23, None),
        (INF, 4.7, (1.883, 40.8)),
        (INF, 0.19, None),
        (8.85, 0.8, (1.94595, 17.98)),  # 5
        (12.934, d6, None),
        (INF, -0.5, None),  # 7: stop
        (3.942, 1.46, (1.4971, 81.56)),
        (-33.818, 0.5, None),
        (3.756, 0.93, (1.497, 81.54)),  # 10
        (6.927, 0.4, (2.001, 29.13)),
        (2.959, 0.37, None),
        (5.936, 1.28, (1.53367, 55.82)),
        (-12.536, d14, None),
        (-16.239, 0.78, (1.53367, 55.82)),  # 15
        (-3.786, 0.32, None),
        (-3.172, 0.4, (1.53367, 55.82)),
        (20.485, d18, None),
        (8.44, 0.9, (1.53367, 55.82)),
        (-24.546, 0.3, None),  # 20
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.7, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9291799B2/example-6")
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
