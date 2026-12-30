"""Miniature camera lens, 6 elements, 1.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.059  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.20526, -0.029567, 0.0052881, -0.0011014, 0.00029057, -9.9076e-05, 0.00011858),
    2: (0.0, 0.13376, -0.0012826, 0.0048239, 0.00070923, 4.9618e-06, 0.00011873, 2.7411e-05),
    3: (0.0, -0.06917, 0.0032731, -0.0018313, 0.00081852, -5.2455e-05, -6.6983e-05, -3.0012e-05),
    4: (0.0, -0.13702, 0.014958, -0.0027438, 0.00016981, 0.00019994, -1.6533e-05, -0.00016581),
    5: (0.0, -0.12304, 0.0083106, -0.0021731, 0.00016432, -9.5161e-05, 0.00021381, -5.322e-05),
    6: (0.0, -0.1572, 0.0010676, 0.0012574, 0.0010963, -0.00051214, 8.1594e-06, 3.0593e-05),
    7: (-1.0, 0.14872, 0.00049153, 0.0052141, -0.0023034, 0.00051327, 8.9561e-05, -4.331e-05),
    8: (-1.0, 0.1935, 0.0089586, 0.00354, -0.002048, 0.00045103, 0.00014897, 2.8094e-05),
    9: (0.0, -0.7087, 0.020122, -0.02044, -0.0076845, -0.0035196, -0.00098084, -5.2444e-05),
    10: (0.0, -0.22359, 0.077737, -0.011219, -0.01305, 0.0035715, -0.00044385, 0.00013809),
    11: (-1.0, 0.47181, -0.036987, -0.020155, -0.010429, 0.0012316, -0.0046106, -0.00047763),
    12: (-1.0, 1.1006, -0.19501, 0.0034503, -0.017875, -0.0085256, -0.0066083, 0.0021952),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-0.8971, 0.1139, 1.537),  # 1
    (-3.9439, 0.0489, None),
    (0.9196, 0.2128, 1.537),
    (3.2276, 0.0851, None),
    (1.2377, 0.2717, 1.537),  # 5
    (-8.3393, 0.207, None),
    (-0.3149, 0.1515, 1.647),
    (-0.4692, 0.01, None),
    (0.8951, 0.4377, 1.537),
    (-1.869, 0.3224, None),  # 10
    (-0.4227, 0.5605, 1.647),
    (-0.4125, 0.01, None),
    (INF, 0.21, 1.51),
    (INF, 0.47, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12736731B2/table-3")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f1"] = focal_length(build(ROWS[0:2], first=1))
out["f2"] = focal_length(build(ROWS[2:4], first=3))
out["f3"] = focal_length(build(ROWS[4:6], first=5))
out["f4"] = focal_length(build(ROWS[6:8], first=7))
out["f5"] = focal_length(build(ROWS[8:10], first=9))
out["f6"] = focal_length(build(ROWS[10:12], first=11))
print(json.dumps(out))
