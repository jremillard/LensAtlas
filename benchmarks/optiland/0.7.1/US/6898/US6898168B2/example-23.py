"""Blue-laser disc optics with doublet coupling lens, NA 0.85, example 23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it
DISTANCE = 7.23  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.699858, -0.00053797, -0.000352488, 5.9579e-05, -1.52115e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.683354, 0.0162029, 0.00154908, 0.00289288, -0.000367711, -0.000358222, 0.000148419, 0.000119603, -3.02302e-05, -1.1052e-05),
    5: (-21.704418, 0.308021, -0.639499, 0.585364, -0.215623, -0.000252265, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.531, 1.0, 1.91409),  # 1
    (2.551, 2.1, 1.71548),
    (-5.765, 5.0, None),
    (1.194, 2.65, 1.52491),
    (-0.975, 0.355, None),  # 5
    (INF, 0.1, 1.6195),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6898168B2/example-23")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
