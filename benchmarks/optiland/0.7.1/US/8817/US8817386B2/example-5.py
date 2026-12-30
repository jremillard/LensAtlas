"""Miniature camera lens, 4 elements, 3.9 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.97513, 0.320444, -0.303459, -0.0683764, 0.638973, -1.33774, 0.644353, -0.039897),
    2: (1.0, -0.12873, 0.271816, -0.738348, 1.58585, -3.31141, 2.83339, -0.00393323),
    4: (0.0, 0.00879167, 0.365977, -0.114796, -1.70676, 5.08156, -4.36121, -7.5449e-09),
    5: (-9.9447, 0.206739, 0.12174, 0.260298, -0.633331, 1.61095, -0.8589, 1.89697e-08),
    6: (-0.767731, -0.194611, -0.155047, -0.405759, 2.23648, -1.76246, 0.712092, -0.00102756),
    7: (-0.681939, -0.0512579, 0.0986701, -0.461014, 0.662726, -0.0224901, -0.0875307, -0.0714675),
    8: (1.0, -0.121926, 0.038336, 0.00703854, -0.00610138, 0.00123671, -8.54871e-05, 0.0),
    9: (-0.375124, -0.175945, 0.0738064, -0.0266234, 0.00648922, -0.000898422, 5.25004e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.27643, 0.497, 1.544),  # 1
    (-16.5157, -0.013, None),
    (INF, 0.044, None),
    (-17.61, 0.284, 1.634),
    (3.1275, 0.565, None),  # 5
    (-1.08334, 0.459, 1.544),
    (-0.94471, 0.83, None),
    (-25.1604, 0.371, 1.535),
    (2.78929, 0.6, None),
    (INF, 0.2, 1.516),  # 10
    (INF, 0.415, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817386B2/example-5")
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
