"""Camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-95.0, 0.28663, -0.2703, 0.29325, -0.23588, 0.12922, -0.040839, 0.0052974, 0.0, 0.0),
    2: (6.9369, 0.26575, 1.0051, -6.5955, 21.937, -40.519, 40.489, -17.194, 0.0, 0.0),
    3: (-18.9452, 0.060938, -1.3877, 8.7706, 29.233, -1173.8, 9556.1, -37862.0, 75487.0, -60862.0),
    4: (3.1168, -0.3968, 3.5883, -37.022, 242.1, -1015.0, 2707.0, -4443.5, 4091.4, -1621.2),
    5: (38.4936, -0.21207, -2.2017, 21.645, -119.74, 419.22, -930.04, 1267.6, -967.39, 316.19),
    6: (-28.2269, -0.082534, -0.16847, 1.0352, -3.1945, 6.8652, -9.0503, 6.5315, -1.939, -0.02341),
    7: (-95.0, -0.14119, 0.81612, -3.6774, 10.77, -20.482, 25.602, -20.244, 9.1199, -1.7734),
    8: (-30.9255, -0.19123, 0.025948, -0.91478, 4.1279, -8.6458, 10.623, -7.6467, 2.9571, -0.47352),
    9: (-2.4044, 0.2356, -0.88925, 1.609, -2.0192, 1.6144, -0.77633, 0.21059, -0.02749, 0.00099526),
    10: (-0.4631, 0.41441, -0.32832, 0.317, -0.48072, 0.49662, -0.29587, 0.10153, -0.018726, 0.0014355),
    11: (-7.229, 0.04293, -0.89662, 1.7372, -2.0753, 1.5753, -0.7453, 0.21154, -0.032838, 0.0021379),
    12: (-3.6764, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-21.4328, 0.4488, 1.54),  # 1
    (2.466425, 0.7635, None),
    (2.77208, 0.6542, 1.55),
    (-1.62574, 0.2245, None),
    (-5.65594, 0.2396, 1.65),  # 5
    (5.516029, 0.089, None),
    (5.790858, 0.3414, 1.55),
    (3.574752, 0.1799, None),
    (2.246711, 0.8749, 1.55),
    (-1.40784, 0.262, None),  # 10
    (0.605712, 0.2324, 1.65),
    (0.372462, 0.4167, None),
    (INF, 0.21, 1.52),
    (INF, 0.2675, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12181634B2/example-12")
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
