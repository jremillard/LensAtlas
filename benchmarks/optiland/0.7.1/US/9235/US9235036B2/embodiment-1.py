"""US9235036B2/embodiment-1: zoom lens, 12 elements, 5.853 to 51.77 mm, f/1.82 to 2.84. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d11, d19, d21, d23
    1: (5.853, 1.817, 0.4, 17.62, 1.8, 5.629, 4.0),
    2: (17.484, 2.38, 12.514, 5.82, 8.125, 4.5, 3.282),
    3: (51.77, 2.837, 23.809, 0.6, 8.93, 8.128, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.07216e-04, -7.87026e-07, -2.65009e-09, 5.77636e-11),
    7: (0.0, -1.23156e-05, -1.49631e-07, 5.93023e-08, -1.28736e-09),
    10: (0.0, -1.59994e-04, -1.19974e-06, 1.28685e-07, -2.70904e-09),
    11: (0.0, -5.36032e-05, -2.21903e-06, 1.23996e-07, -2.42645e-09),
    12: (0.0, 8.36705e-06, 2.38087e-06, -5.4295e-08, 2.33924e-09),
    13: (0.0, 1.4482e-04, 3.18838e-06, -7.98069e-08, 3.71335e-09),
    18: (0.0, -6.65852e-05, -2.13739e-06, 5.34555e-08, -5.72822e-11),
    19: (0.0, 3.40097e-05, -1.76991e-06, 4.7861e-08, 2.14519e-10),
    20: (0.0, 3.81121e-04, -7.02291e-06, 7.04862e-10, -1.41841e-10),
    21: (0.0, 3.48972e-04, -1.60653e-06, -9.4288e-08, -1.6713e-10),
    22: (0.0, -1.38772e-04, 2.4163e-06, -1.04634e-08, 1.20208e-10),
    23: (0.0, -1.20115e-04, 1.7926e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (59.579, 0.8, (1.847, 23.784)),  # 1
        (32.634, 4.45, (1.593, 68.623)),
        (-468.105, 0.15, None),
        (34.666, 3.05, (1.729, 54.673)),
        (121.909, d5, None),  # 5
        (530.647, 0.4, (1.773, 49.466)),
        (8.172, 4.134, None),
        (-12.126, 0.3, (1.773, 49.624)),
        (32.444, 0.2, None),
        (18.273, 1.451, (2.002, 19.325)),  # 10
        (-568.137, d11, None),
        (11.614, 2.9, (1.755, 51.157)),
        (483.795, 2.611, None),
        (INF, 0.55, None),  # 14: stop
        (13.591, 1.503, (1.593, 67.001)),  # 15
        (-123.172, 0.5, (1.847, 23.784)),
        (10.567, 1.05, None),
        (15.267, 1.686, (1.697, 55.46)),
        (-22.992, d19, None),
        (112.283, 0.35, (1.525, 56.238)),  # 20
        (9.565, d21, None),
        (10.603, 2.76, (1.729, 54.041)),
        (73.561, d23, None),
        (INF, 0.36, (1.517, 64.166)),
        (INF, 1.201, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9235036B2/embodiment-1")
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
