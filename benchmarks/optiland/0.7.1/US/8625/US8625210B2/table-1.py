"""Camera lens, 4 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -2.6132567, 73.09426, -3041.4389, 37217.507, 1144.2817, -3587.0147, 228907.05),
    4: (-13.60203, -9.6468524, 126.87827, -1731.2702, 12969.31, 2396.5052, -737768.44, 3417732.6),
    5: (-49.9946, 4.1097678, -64.356174, 596.94837, -1981.0921, -11973.786, 115195.88, -252363.83),
    8: (1.095574, 1.859126, -19.888752, 133.55797, -398.74397, -480.14211, 5863.3082, -9972.8141),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.128, 0.0563, 1.52),  # 1
    (INF, 0.2567, 1.51),
    (INF, 0.1815, 1.52),
    (-0.513, 0.0428, None),
    (1.471, 0.1155, 1.52),  # 5
    (INF, 0.2567, 1.51),
    (INF, 0.0599, 1.52),
    (1.071, 0.3, None),
    (INF, 0.4, 1.5168),
    (INF, 0.061, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8625210B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
