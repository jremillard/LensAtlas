"""Ultra wide-angle camera lens, 8 elements, 1.39 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.07  # no value depends on it
DISTANCE = 4750.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-33.5619, 0.089298, -0.054309, 0.022149, -0.0063682, 0.001168, -0.00011917, 5.1661e-06),
    4: (0.1798, 0.10247, -0.038395, -0.0045302, 0.0081931, 0.0019099, -0.0040485, 0.0010603),
    5: (-99.9, -0.020096, -0.0032065, -0.0095992, 0.01287, -0.01103, 0.0046511, -0.00076454),
    6: (-3.3537, -0.033965, 0.01011, -0.030157, 0.039085, -0.02627, 0.0088194, -0.0011369),
    8: (-0.8256, -0.0017583, -0.017643, 0.015077, -0.0069004, -0.00042219, 0.0016891, -0.00044624),
    9: (0.0356, 0.098444, -0.044437, 0.013198, 0.001689, -0.0088315, 0.0053311, -0.0010075),
    10: (-26.0241, -0.23813, 0.14589, 0.0069229, -0.074235, 0.043334, -0.010024, 0.00075499),
    11: (-1.0773, -0.20844, 0.14023, -0.062861, 0.017298, -0.0027494, 0.0002293, -9.3904e-06),
    12: (0.0545, 0.34993, -0.33086, 0.20183, -0.078038, 0.018841, -0.0026066, 0.00015898),
    13: (-0.0513, 0.010765, -0.03822, 0.035533, -0.021289, 0.0077995, -0.0015001, 0.0001173),
    14: (-1.0451, -0.088282, 0.045396, -0.020367, 0.0062777, -0.0011803, 0.00012359, -5.5793e-06),
    15: (-0.7712, -0.031592, 0.022121, -0.0074006, 0.0015974, -0.00021927, 1.8806e-05, -7.99e-07),
    16: (-1.0172, 0.18244, -0.10551, 0.041941, -0.010852, 0.0017009, -0.00014513, 5.1556e-06),
    17: (-0.6022, 0.19951, -0.093892, 0.029126, -0.0061129, 0.0008153, -6.0967e-05, 1.9044e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.6597, 0.2677, 1.6),  # 1
    (2.2298, 1.7397, None),
    (8.6153, 0.285, 1.49),
    (1.8291, 1.0904, None),
    (-32.9125, 1.0353, 1.75),  # 5
    (-6.0462, 0.3429, None),
    (INF, 0.2995, None),
    (5.8605, 0.7534, 1.7),
    (-2.1404, 0.0285, None),
    (10.0092, 0.2539, 1.76),  # 10
    (1.7836, 0.2463, None),
    (-2.8679, 0.8075, 1.61),
    (-3.6196, 0.0285, None),
    (1.7242, 1.7985, 1.6),
    (-2.9927, 0.084, None),  # 15
    (-1.4132, 0.2847, 1.76),
    (-2.639, 1.1043, None),
    (INF, 0.1995, 1.52),
    (INF, 0.4655, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12717151B2/embodiment-7")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
