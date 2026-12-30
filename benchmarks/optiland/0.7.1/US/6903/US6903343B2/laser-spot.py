"""US6903343B2: Folded telescope for a laser spot at 1064 nm, 276 mm, F/4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 1.064  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.71138, 7.81079515e-09, -8.67331508e-12, 7.68734099e-15, -2.08584022e-18),
    4: (-1.71138, 7.81079515e-09, -8.67331508e-12, 7.68734099e-15, -2.08584022e-18),
    5: (0.0, 3.08940027e-07, 4.75218291e-10, -2.88647494e-12, 6.84051841e-15),
    8: (0.0, 3.16632681e-07, -2.39413866e-10, 3.12855758e-13, 1.24260245e-15),
    11: (0.0, 3.08940027e-07, 4.75218291e-10, -2.88647494e-12, 6.84051841e-15),
    17: (0.0, 2.3387594e-06, 1.58414295e-07, -4.26312941e-11, -5.80066272e-15),
    19: (0.0, 1.58283387e-05, 6.43681508e-09, -9.90914423e-11, 3.10011482e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 76.2, None),  # 1
    (-236.797214, 7.62, 1.428534),
    (-287.618212, -7.62, "mirror"),
    (-236.797214, -68.58, None),
    (-414.972972, -3.302, 2.46929),  # 5
    (-222.055885, -3.302, None),
    (99.0238535, -3.302, 2.46929),
    (140.259497, 3.302, "mirror"),
    (99.0238535, 3.302, None),
    (-222.055885, 3.302, 2.46929),  # 10
    (-414.972972, 43.18, None),
    (88.9, 2.54, 1.428534),
    (315.464863, 11.8803445, None),
    (640.53263, 2.54, 2.482134),
    (63.1424701, 11.43, None),  # 15
    (-14.9414164, 3.81, 2.482134),
    (-13.0228127, 30.48, None),
    (18.6912928, 5.08, 2.482134),
    (70.9276938, 0.254, None),
    (10.6783998, 2.54, 1.428534),  # 20
    (6.858, 6.35, None),
    (INF, 0.508, 2.593302),
    (INF, 3.556, 2.593302),
    (INF, 0.508, None),
    (INF, 0.508, 1.754553),  # 25
    (INF, 0.889, None),
    (INF, 0.0, None),
    (INF, 0.508, 1.754553),
    (INF, 24.13, None),
    (INF, 0.762, 3.486409),  # 30
    (INF, 0.0, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6903343B2/laser-spot")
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
