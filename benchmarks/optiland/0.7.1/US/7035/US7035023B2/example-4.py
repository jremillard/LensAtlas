"""Miniature camera lens, 3 elements, 4.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (10.3994, -0.0807407, 0.0448985, -0.395718, 0.380434),
    3: (-4.63697, -0.275335, 0.24466, -0.213547, 0.0685467),
    4: (-2.02576, -0.0795402, 0.188531, -0.185872, 0.0808186),
    5: (0.0441681, 0.0182612, 0.0304258, -0.0131251, 0.00220164),
    6: (-6.30152, 0.0040827, -0.000283674, 5.69613e-05, -3.41579e-06),
    7: (-30.3996, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (4.389, 1.3, 1.63246),
    (-1.201, 0.31, None),
    (-0.814, 1.0, 1.7143),
    (-6.908, 0.7, None),  # 5
    (2.297, 1.45, 1.63246),
    (9.708, 0.5, None),
    (INF, 0.75, 1.51633),
    (INF, 0.920712, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-4")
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
