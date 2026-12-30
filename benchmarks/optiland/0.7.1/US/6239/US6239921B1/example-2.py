"""Camera lens, 5 elements, 4.45 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0043603, -0.00017532, 2.861e-06, 0.0, 0.0),
    4: (0.0, 0.0055611, 0.00040608, -2.7235e-05, 0.0, 0.0),
    9: (0.0, 0.00015732, 0.00016687, -1.334e-05, 8.9463e-07, 0.0),
    10: (0.0, 0.0022715, -2.6768e-05, 5.9965e-05, -9.1076e-06, 5.5344e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.686, 3.626, 1.84666),  # 1
    (6.424, 0.981, None),
    (11.553, 1.0, 1.5251),
    (2.905, 6.624, None),
    (INF, 1.0, None),  # 5
    (24.958, 0.75, 1.7985),
    (5.195, 3.108, 1.7725),
    (-8.873, 1.211, None),
    (6.159, 2.516, 1.5251),
    (-37.132, 0.784, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 1.999491, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239921B1/example-2")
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
