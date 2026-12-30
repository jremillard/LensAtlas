"""Miniature camera lens, 5 elements, 3.817 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.6677, 0.0069401, 0.0024205, -0.044637, 0.019632, -0.0085167, -0.15462, 0.12156),
    2: (-433.37, -0.054797, -0.08942, 0.024258, -0.066732, 0.045657, 0.041137, -0.049494),
    3: (-50.643, -0.052079, -0.093434, 0.10738, -0.073691, 0.070797, 0.012386, -0.027316),
    4: (-0.58141, -0.017187, 0.023952, 0.06016, -0.081253, 0.07367, -0.0033502, -0.016693),
    5: (-1085.6, -0.016284, -0.01228, 0.018741, 0.0, 0.0, 0.0, 0.0),
    6: (199.42, -0.020834, 0.0056284, 0.00036947, 0.0, 0.0, 0.0, 0.0),
    7: (1.4629, 0.040029, -0.052821, 0.055559, -0.017417, 0.00033106, -0.00020623, 0.0011533),
    8: (-4.0994, -0.11206, 0.050696, -0.013617, 0.011581, -0.00083457, 3.468e-05, -0.0002004),
    9: (5.8812, -0.12595, 0.024112, 0.00036226, -0.00047267, 1.4286e-05, 1.4447e-05, -2.524e-06),
    10: (-6.0811, -0.069529, 0.019893, -0.005368, 0.00078527, -4.2012e-05, -3.8464e-06, 4.199e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.65614, 0.605, 1.5441),  # 1
    (-18.31289, 0.05, None),
    (6.4344, 0.34, 1.6355),
    (2.01053, 0.355, None),
    (56.03063, 0.38, 1.5441),  # 5
    (-18.67676, 0.34, None),
    (-2.37114, 0.52, 1.5441),
    (-0.78669, 0.07, None),
    (5.878, 0.475, 1.5441),
    (0.75939, 0.5, None),  # 10
    (INF, 0.3, 1.5441),
    (INF, 0.615, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9176302B2/embodiment-5")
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
