"""Miniature camera lens, 6 elements, 7.5 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.73, 0.03554, -0.01308, 0.0368, -0.05694, 0.05587, -0.03465, 0.0132, -0.00284, 0.00026),
    2: (-6.668, -0.09563, 0.2552, -0.3859, 0.4447, -0.397, 0.2482, -0.09855, 0.02202, -0.0021),
    3: (-11.18, -0.08302, 0.2198, -0.4885, 0.9325, -1.226, 1.009, -0.4921, 0.1301, -0.01437),
    4: (3.19, -0.01161, 0.2245, -1.631, 5.124, -9.311, 10.51, -7.294, 2.882, -0.5009),
    5: (-13.0, -0.07157, 0.3716, -2.113, 6.613, -12.31, 14.35, -10.29, 4.166, -0.7364),
    6: (-8.25, -0.06067, 0.3861, -2.021, 7.226, -15.77, 21.69, -18.31, 8.668, -1.769),
    7: (10.09, -0.1073, 0.04459, 0.7128, -2.668, 5.491, -7.086, 5.57, -2.437, 0.452),
    8: (-4.083, -0.07602, 0.1731, 0.04379, -0.3959, 0.6996, -0.6911, 0.3745, -0.103, 0.01132),
    9: (-13.64, -0.03496, -0.0982, 0.2114, -0.2815, 0.2338, -0.1183, 0.03747, -0.00719, 0.00065),
    10: (4.422, 0.03985, -0.2371, 0.2997, -0.2726, 0.1799, -0.08353, 0.02647, -0.00504, 0.00042),
    11: (0.6571, 0.1275, -0.3031, 0.2705, -0.1538, 0.06748, -0.02173, 0.00456, -0.00054, 3e-05),
    12: (2.756, 0.02527, -0.09362, 0.05901, -0.01293, -0.00122, 0.00104, -0.00015, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.828, 1.27, 1.54),  # 1
    (-13.341, 0.03, None),
    (14.498, 0.23, 1.66),
    (3.733, 0.166, None),
    (4.043, 0.23, 1.64),  # 5
    (2.757, 1.064, None),
    (-7.822, 0.267, 1.54),
    (4.597, 0.875, None),
    (-60.605, 0.579, 1.64),
    (-7.437, 0.307, None),  # 10
    (-3.503, 0.543, 1.54),
    (-5.729, 0.38, None),
    (INF, 0.11, None),
    (INF, 0.35, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12276864B2/table-3")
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
