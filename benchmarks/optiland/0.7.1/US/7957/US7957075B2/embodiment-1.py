"""Miniature camera lens, 3 elements, 4.88 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.480209, 0.0242094, 0.00554097, 0.00668612, 0.0, 0.0, 0.0),
    3: (0.0, 0.0105299, -0.00238629, 0.0, 0.0, 0.0, 0.0),
    4: (-1.82721, -0.226338, 0.40088, -0.445249, 0.352195, -0.155149, 0.0),
    5: (-1.39957, 0.00579501, 0.0830761, -0.0180444, 0.00186474, 0.0, 0.0),
    6: (-23.5772, -0.0078894, 0.0015328, -0.00119956, 0.000380059, -3.9234e-05, 0.0),
    7: (0.0, -0.0254999, 0.00521931, -0.00131101, 0.000111021, 3.62034e-06, -1.01772e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.224, None),  # 1
    (1.60677, 0.546, 1.543),
    (4.7257, 1.254, None),
    (-0.67121, 0.392, 1.632),
    (-0.99378, 0.07, None),  # 5
    (3.6589, 1.7, 1.53),
    (-50.0, 1.0, None),
    (INF, 0.4, 1.517),
    (INF, 0.827, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7957075B2/embodiment-1")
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
