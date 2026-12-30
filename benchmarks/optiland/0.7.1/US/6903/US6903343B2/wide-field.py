"""US6903343B2: Folded infrared telescope, wide field, 115 mm, F/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 4.3  # um
STOP = 22
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.77226817e-07, -1.7428883e-09, 4.24389417e-12, -5.27054288e-15),
    11: (0.0, -3.59703239e-06, -3.8294679e-08, -8.03908801e-12, -1.71066818e-15),
    14: (0.0, 1.58283387e-05, 6.43681508e-09, -9.90914423e-11, 3.10011482e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-32.7896987, 3.81, 1.406725),  # 1
    (-38.912403, 20.32, None),
    (158.869103, 5.08, 2.40996),
    (-372.432782, 12.746482, None),
    (282.563422, 5.08, 1.406725),  # 5
    (330.20338, 24.765, None),
    (INF, -33.655, "mirror"),
    (-13.253593, -4.572, 3.42429),
    (-9.64988697, -11.43, None),
    (26.5270678, -5.08, 2.432024),  # 10
    (17.6195307, -16.383, None),
    (INF, 11.557, "mirror"),
    (18.6912928, 5.08, 2.432024),
    (70.9276938, 0.254, None),
    (10.6805578, 2.54, 1.406725),  # 15
    (6.858, 6.35, None),
    (INF, 0.508, 2.512965),
    (INF, 3.556, 2.512965),
    (INF, 0.508, None),
    (INF, 0.508, 1.661534),  # 20
    (INF, 0.889, None),
    (INF, 0.0, None),
    (INF, 0.508, 1.661534),
    (INF, 24.13, None),
    (INF, 0.762, 3.42429),  # 25
    (INF, 0.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6903343B2/wide-field")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
