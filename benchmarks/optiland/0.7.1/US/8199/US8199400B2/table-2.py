"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, first example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 21
EPD = 1.0  # no value depends on it
DISTANCE = 35.375532  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    9: (-0.452326, 0.0, 7.69e-14, -1.99e-18, 4.9e-22, -2.26e-26, 5.71e-31),
    10: (-0.261902, 0.0, -1.44e-15, 2.07e-19, -1.14e-23, -5.61e-28, 4e-32),
    18: (0.0, 9.85e-08, 6.78e-13, -8.47e-17, -2.33e-21, -3.9e-27, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (131.949135, 35.970704, 1.56038308),  # 1
    (406.761557, 104.80906, None),
    (3059.843345, 27.506721, 1.56038308),
    (-198.500428, 1.017885, None),
    (130.040913, 27.00543, 1.5607857),  # 5
    (645.092151, 131.039998, None),
    (295.611694, 27.141936, 1.5607857),
    (-488.184201, 269.934616, None),
    (-168.378905, -229.757172, "mirror"),
    (191.880744, 321.03168, "mirror"),  # 10
    (3866.479073, 15.0, 1.56038308),
    (200.296391, 23.187613, None),
    (-853.282183, 12.0, 1.56038308),
    (183.221555, 40.757592, None),
    (-260.121033, 40.375633, 1.56038308),  # 15
    (-119.830244, 1.000373, None),
    (377.105699, 25.88629, 1.56038308),
    (806.870168, 6.60952, None),
    (402.481304, 53.968509, 1.56038308),
    (-239.942098, 30.458674, None),  # 20
    (INF, 0.0, None),
    (448.147113, 83.062268, 1.56038308),
    (-279.740357, 1.0, None),
    (225.5812, 54.802627, 1.56038308),
    (-998.977091, 1.0, None),  # 25
    (66.501558, 33.495315, 1.56038308),
    (131.610919, 0.100001, None),
    (49.614771, 31.476238, 1.56038308),
    (INF, 3.0, 1.43667693),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8199400B2/table-2")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
