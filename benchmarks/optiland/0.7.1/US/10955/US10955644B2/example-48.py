"""US10955644B2/example-48: zoom lens, 29 elements, 190 to 486.79 mm, f/5.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, d5, d8, d11, d27, d30, d33
    1: (190.0, 5.69, 40.74, 6.64, 57.66, 3.36, 21.79, 2.44),
    2: (298.05, 5.69, 68.03, 8.58, 28.43, 5.5, 19.42, 2.67),
    3: (486.79, 5.69, 91.76, 11.78, 1.5, 2.7, 22.37, 2.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, -1.00822e-05, -3.38389e-09, -6.53625e-11, 7.04643e-14),
    26: (0.0, 5.94989e-06, -4.70284e-09, -8.66496e-11, 2.20225e-13),
}  # fmt: skip


def rows(d5, d8, d11, d27, d30, d33):
    """Surfaces 1 to 48: radius, thickness, (index, Abbe number)."""
    return [
        (154.683, 9.03, (1.48749, 70.23)),  # 1
        (-2082.738, 0.3, None),
        (131.373, 3.0, (1.72047, 34.71)),
        (77.338, 12.73, (1.43875, 94.66)),
        (754.277, d5, None),  # 5
        (9590.851, 1.9, (1.48749, 70.23)),
        (38.397, 6.7, (1.84666, 23.78)),
        (54.151, d8, None),
        (-110.925, 1.7, (1.816, 46.62)),
        (133.812, 3.0, (1.80809, 22.76)),  # 10
        (188.184, d11, None),
        (80.864, 6.73, (1.7495, 35.28)),
        (-206.59, 10.45, None),
        (49.089, 7.94, (1.497, 81.54)),
        (-90.388, 1.8, (1.8061, 33.27)),  # 15
        (58.845, 0.25, None),
        (34.457, 10.0, (1.8081, 22.76)),
        (21.652, 6.5, (1.43875, 94.66)),
        (160.185, 3.5, None),
        (72.399, 3.74, (1.788, 47.37)),  # 20
        (-60.172, 0.9, (1.51823, 58.9)),
        (29.035, 7.32, None),
        (-40.205, 0.9, (1.72916, 54.68)),
        (-529.151, 4.32, None),
        (28.004, 8.63, (1.58313, 59.38)),  # 25
        (-42.075, 2.55, None),
        (INF, d27, None),  # 27: stop
        (200.928, 1.0, (1.83481, 42.73)),
        (21.638, 2.0, (1.85478, 24.8)),
        (25.212, d30, None),  # 30
        (-81.176, 2.59, (1.8061, 33.27)),
        (-23.145, 1.0, (1.6968, 55.53)),
        (39.116, d33, None),
        (43.781, 4.0, (1.54814, 45.79)),
        (-43.116, 2.3, None),  # 35
        (16.297, 5.19, (1.48749, 70.23)),
        (-95.148, 0.2, None),
        (53.892, 1.0, (1.497, 81.54)),
        (26.656, 1.8, None),
        (-602.828, 0.9, (1.881, 40.14)),  # 40
        (13.128, 6.11, (1.673, 38.15)),
        (-15.421, 0.9, (1.881, 40.14)),
        (16.292, 0.51, None),
        (18.2, 3.2, (1.68893, 31.07)),
        (204.656, 4.72, None),  # 45
        (-57.501, 4.6, (1.7495, 35.28)),
        (-20.495, 1.3, (1.8081, 22.76)),
        (-36.814, 28.56, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10955644B2/example-48")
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
