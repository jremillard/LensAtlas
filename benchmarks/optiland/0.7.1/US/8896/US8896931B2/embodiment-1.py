"""US8896931B2/embodiment-1: zoom lens, 7 elements, 6.7 to 32.156 mm, f/3.6 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d8, d11, d15
    1: (6.7, 3.6, 0.938, 16.49, 5.603, 8.35),
    2: (14.679, 4.0, 9.584, 7.84, 3.215, 10.74),
    3: (32.156, 4.12, 16.536, 0.89, 1.438, 12.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.44e-05, 5.013e-07, -2.225e-09, 0.0),
    2: (0.0, 2.044e-06, 5.85e-08, 1.151e-09, 0.0),
    3: (0.0, 2.979e-05, -6.969e-07, 1.838e-09, 0.0),
    4: (0.0, 6.923e-05, -5.377e-07, 5.925e-10, 0.0),
    5: (0.0, 5.618e-04, -1.519e-06, 0.0, 0.0),
    6: (0.0, -7.828e-04, 3.872e-05, -1.26e-06, 3.542e-08),
    7: (0.0, -1.555e-04, 3.11e-05, -3.74e-07, 0.0),
    8: (0.0, 1.326e-04, 2.375e-05, -7.142e-07, 0.0),
    9: (0.0, -4.383e-05, -6.224e-06, 8.5e-07, -1.011e-07),
    10: (0.0, 7.456e-05, 3.269e-06, 0.0, 0.0),
    12: (0.0, -6.613e-04, -2.338e-05, -4.589e-07, 7.087e-08),
    13: (0.0, -1.079e-03, 3.018e-05, 0.0, 0.0),
    14: (0.0, -1.24e-03, 2.902e-05, 6.1e-07, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-219.982, 0.8, (1.635, 23.868)),  # 1
        (37.795, 1.261, None),
        (19.107, 4.963, (1.531, 55.907)),
        (-26.558, d4, None),
        (-11.325, 0.7, (1.531, 55.907)),  # 5
        (5.38, 2.029, None),
        (7.678, 1.554, (1.635, 23.868)),
        (12.601, d8, None),
        (9.267, 0.952, (1.531, 55.907)),
        (18.326, 1.0, None),  # 10
        (INF, d11, None),  # 11: stop
        (7.099, 3.3, (1.497, 81.558)),
        (-12.474, 0.801, None),
        (11.525, 0.55, (1.635, 23.868)),
        (5.469, d15, None),  # 15
        (INF, 0.38, (1.552, 63.423)),
        (INF, 1.84, None),
        (INF, 0.5, (1.517, 64.197)),
        (INF, 0.99, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8896931B2/embodiment-1")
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
