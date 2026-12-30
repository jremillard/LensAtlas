"""Folded mirror tele lens for a phone camera, 33.534 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.4609, -0.00020556, 5.4159e-06, -3.1402e-07, 5.145e-09, -1.1266e-10, 2.7914e-12, -3.891e-14, 2.6575e-16, -6.9802e-19),
    2: (5.5497, -0.00062857, 2.356e-05, -1.1453e-06, 3.0617e-08, -4.7132e-10, 4.2594e-12, -2.0805e-14, 4.3673e-17, -4.4595e-22),
    4: (-0.06344, -0.00021679, 3.8644e-05, -2.0355e-06, 6.3577e-08, -1.2056e-09, 1.4196e-11, -1.0226e-13, 4.1505e-16, -7.2975e-19),
    5: (0.014348, -4.2113e-05, 8.1592e-06, -4.118e-07, 1.1565e-08, -2.0602e-10, 2.4124e-12, -1.8102e-14, 7.8766e-17, -1.5096e-19),
    6: (-0.06344, -0.00021679, 3.8644e-05, -2.0355e-06, 6.3577e-08, -1.2056e-09, 1.4196e-11, -1.0226e-13, 4.1505e-16, -7.2975e-19),
    7: (5.5497, -0.00062857, 2.356e-05, -1.1453e-06, 3.0617e-08, -4.7132e-10, 4.2594e-12, -2.0805e-14, 4.3673e-17, -4.4595e-22),
    8: (2.1853, 2.3535e-05, -0.0038222, 0.0050183, -0.0041378, 0.0021293, -0.00068904, 0.00013607, -1.4957e-05, 7.0111e-07),
    9: (5.5497, -0.00062857, 2.356e-05, -1.1453e-06, 3.0617e-08, -4.7132e-10, 4.2594e-12, -2.0805e-14, 4.3673e-17, -4.4595e-22),
    10: (-0.50079, -0.0097894, 0.019765, -0.048013, 0.061995, -0.049202, 0.02438, -0.0073413, 0.0012266, -8.708e-05),
    11: (-0.68872, -0.0087807, 0.0043033, -0.0041021, 0.0024239, -0.00088453, 0.00020066, -2.7549e-05, 2.0921e-06, -6.7357e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.13925, 3.582, 1.5163),  # 1
    (-113.466, -0.678, None),
    (INF, 3.102, None),
    (-11.64041, 0.557, 1.5806),
    (-15.35171, -0.557, "mirror"),  # 5
    (-11.64041, -2.424, None),
    (-113.466, -2.937, 1.5163),
    (-6.38482, 2.937, "mirror"),
    (-113.466, 1.087, None),
    (-1.96544, 1.814, 1.9019),  # 10
    (-3.37331, 0.4, None),
    (INF, 0.21, 1.5168),
    (INF, 0.317, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11428901B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
out["f"] = focal_length(lens)
out["f3"] = focal_length(build(ROWS[9:11], first=10))
out["IH"] = None  # this program cannot calculate it
print(json.dumps(out))
