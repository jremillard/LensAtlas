"""Miniature camera lens, 7 elements, 4.39 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.49883, -0.015448, 0.025393, -0.051203, 0.046728, -0.025356, 0.0085264, -0.0015174),
    2: (609.71, -0.049767, 0.093819, -0.098128, 0.062886, -0.02398, 0.0042379, -0.00051591),
    3: (6.0197, -0.16145, 0.19285, -0.20881, 0.15312, -0.079233, 0.023179, -0.0031955),
    4: (0.83249, -0.1453, 0.16579, -0.20918, 0.19097, -0.11705, 0.039343, -0.0054667),
    5: (23.864, -0.034055, -0.0057843, -0.017485, 0.015169, -0.0062372, 0.0014518, -0.00034346),
    6: (23.562, -0.050443, -0.0029739, -0.020553, 0.012777, -0.006924, 0.0015365, -8.6411e-05),
    7: (-7.6512, -0.04275, 0.0020231, -0.020019, 0.011746, -0.0071053, 0.0017105, -5.8947e-05),
    8: (5.4048, -0.033836, 0.012708, -0.035766, 0.017263, 0.0058468, -0.0068355, 0.0016607),
    9: (-4.2052, 0.013378, 0.011621, -0.068685, 0.070095, -0.029022, 0.0048587, -0.00022674),
    10: (-0.14458, 0.071101, -0.063199, 0.050802, -0.02051, 0.0049633, -0.00080993, 7.1542e-05),
    11: (-11.76, 0.071101, -0.082175, 0.041563, -0.015232, 0.0029211, -0.00020619, -5.4088e-07),
    12: (-11.091, 0.046205, -0.029411, 0.0047914, -0.0002842, -1.552e-05, -7.0034e-07, -3.9834e-08),
    13: (-1.1291, -0.18738, 0.056999, -0.0091253, 0.0007523, -0.00038044, -1.9423e-06, 1.0498e-07),
    14: (-0.80186, -0.17617, 0.059866, -0.017129, 0.0032707, 9.9071e-06, 2.3929e-05, -6.1956e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.038, 0.695, 1.5385),  # 1
    (31.299, 0.07, None),
    (3.558, 0.23, 1.847),
    (2.121, 0.336, None),
    (6.938, 0.399, 1.5449),  # 5
    (7.2, 0.164, None),
    (6.432, 0.36, 1.5449),
    (-9.304, 0.36, None),
    (-1.517, 0.245, 1.6355),
    (-2.08, 0.037, None),  # 10
    (2.764, 0.455, 1.5449),
    (4.026, 0.3, None),
    (2.131, 0.712, 1.5403),
    (1.522, 0.425, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.553, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11209618B2/embodiment-2")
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
