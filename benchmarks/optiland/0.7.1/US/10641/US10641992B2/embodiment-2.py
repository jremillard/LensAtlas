"""Miniature camera lens, 7 elements, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1185, 0.0075071, 0.012251, -0.0093932, 0.006389, 0.0013829, -0.0028371, 0.001116),
    2: (-244.1022, -0.034812, 0.052721, -0.015255, -0.011118, 0.0040882, 0.0051648, -0.0024299),
    3: (-30.5663, -0.023353, 0.020224, 0.010015, -0.016725, -0.0011067, 0.010393, -0.0042116),
    4: (-8.2862, 0.0074843, 0.016295, 0.0079872, -0.0047399, 0.00028401, -0.00019066, 0.0027627),
    5: (228.8702, 0.023073, -0.078543, 0.00097796, 0.026921, -0.010389, -0.026939, 0.01682),
    6: (161.6682, -0.025193, -0.038235, 0.0035846, -0.0021624, -0.0012104, 0.00083505, 6.2395e-05),
    7: (-55.6892, -0.083061, 0.00342, 0.0029898, 0.0026649, 0.00067076, -0.00020818, -0.00041788),
    8: (-49.4917, -0.073815, -0.01019, 0.0027608, 0.0020124, 0.00034495, -2.6643e-05, -0.00013578),
    9: (-38.3149, -0.030457, -0.033142, -0.0045899, 0.0064159, 0.0018756, -0.00036923, -0.00015588),
    10: (-2.5307, -0.044617, 0.0012685, -0.0012574, 0.00087775, 0.00047903, 8.5792e-05, -6.0064e-05),
    11: (-35.0466, -0.064961, 0.011143, -6.8077e-05, -0.0012874, 0.00012948, 2.63e-05, -4.7169e-07),
    12: (-34.3016, -0.010062, -0.0028374, 0.00023024, 2.9239e-05, 7.5871e-07, -2.9373e-08, -2.9615e-08),
    13: (45.2589, -0.02693, 0.0043242, 3.534e-05, -2.1229e-05, -7.6069e-07, 6.1723e-08, 4.3677e-09),
    14: (-7.8671, -0.033877, 0.0050303, -0.00053696, 2.863e-05, 3.1911e-07, -1.8135e-08, -5.611e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.925, 0.584, 1.5441),  # 1
    (5.416, 0.06, None),
    (2.75, 0.25, 1.8902),
    (2.26, 0.615, None),
    (-35.436, 0.319, 1.5441),  # 5
    (-80.873, 0.032, None),
    (4.503, 0.328, 1.731),
    (4.661, 0.246, None),
    (-9.402, 0.882, 1.5352),
    (-1.284, 0.031, None),  # 10
    (22.099, 0.45, 1.5855),
    (4.257, 0.471, None),
    (-20.949, 0.305, 1.5352),
    (2.066, 0.5, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.229, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10641992B2/embodiment-2")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
