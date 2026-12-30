"""Camera lens, 8 elements, 6 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (-0.4, -0.000372757, -5.62333e-06, -2.23363e-07, -7.20448e-10, -3.615e-11, 2.1958e-14, 8.93836e-15, -1.95337e-15),
    14: (0.0, -0.000307134, 2.41618e-06, -1.97489e-07, 2.81138e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (29.27, 1.2, 1.497),  # 1
    (8.686, 1.93, None),
    (16.3, 1.3, 1.51633),
    (4.996, 10.82, None),
    (18.093, 1.74, 1.816),  # 5
    (-65.958, 6.33, None),
    (INF, 3.5, None),
    (-117.284, 2.16, 1.497),
    (-7.276, 1.08, 1.69895),
    (-20.437, 0.2, None),  # 10
    (12.38, 1.0, 1.72825),
    (9.073, 2.73, 1.497),
    (-34.716, 3.41, None),
    (17.213, 1.5, 1.51633),
    (198.652, 6.29, None),  # 15
    (INF, 1.5, 1.5),
    (INF, 0.6, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369030B2/example-3")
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
