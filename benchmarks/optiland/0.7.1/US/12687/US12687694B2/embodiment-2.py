"""Miniature camera lens, 7 elements, 5.445 mm, f/1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.11, 0.020048, 0.0036658, -0.0028801, 0.0059518, -0.0051403, 0.0022376, -0.00040535, 0.0, 0.0),
    2: (-75.0, 0.061848, -0.1209, 0.20938, -0.29719, 0.29889, -0.19954, 0.083363, -0.019684, 0.0020009),
    3: (-48.998, -0.007945, 0.0040977, 0.0049952, 0.0016959, -0.0026633, 0.00090549, 0.0, 0.0, 0.0),
    4: (20.189, -0.0076065, -0.00045266, 0.038688, -0.050277, 0.038397, -0.010533, -0.0030122, 0.0020834, 0.0),
    5: (-10.0, -0.039368, -0.024438, 0.098106, -0.21335, 0.2631, -0.188, 0.072993, -0.011849, 0.0),
    6: (-72.387, -0.038437, -0.0053159, 0.036011, -0.083724, 0.10189, -0.07192, 0.030152, -0.0067328, 0.00059259),
    7: (-10.0, -0.043376, 0.030412, -0.079679, 0.11256, -0.098273, 0.051129, -0.014576, 0.0020014, -9.3038e-05),
    8: (2.1147, -0.047842, 0.030359, -0.045012, 0.0371, -0.018389, 0.0052235, -0.00067046, 8.7528e-07, 5.1045e-06),
    9: (-20.0, -0.071449, 0.075561, -0.076061, 0.051204, -0.024372, 0.0075454, -0.0014451, 0.00015702, -7.3901e-06),
    10: (-9.9401, -0.16322, 0.12206, -0.079462, 0.040832, -0.015546, 0.0038815, -0.00057987, 4.6678e-05, -1.5553e-06),
    11: (-1.1082, -0.057495, 0.0075921, -0.0062609, 0.0021315, -0.00030429, 1.8052e-05, 3.8138e-08, -5.1306e-08, 1.6465e-09),
    12: (60.0, 0.084896, -0.057656, 0.017702, -0.0033755, 0.00044148, -4.1204e-05, 2.6552e-06, -1.0411e-07, 1.8269e-09),
    13: (-3.5039, -0.035491, 0.015762, -0.0021775, 2.6118e-05, 2.4815e-05, -2.9234e-06, 1.4839e-07, -3.4983e-09, 2.9084e-11),
    14: (-9.5351, -0.046357, 0.019811, -0.0059668, 0.0011493, -0.00014332, 1.1423e-05, -5.5736e-07, 1.5108e-08, -1.7397e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.908, 0.919, 1.4969),  # 1
    (5.001, 0.13, None),
    (8.411, 0.297, 1.67),
    (6.89, 0.343, None),
    (21.742, 0.267, 1.67),  # 5
    (17.745, 0.272, None),
    (-41.708, 0.575, 1.4969),
    (-19.861, 0.483, None),
    (7.413, 0.34, 1.5658),
    (4.39, 0.147, None),  # 10
    (2.651, 0.359, 1.5444),
    (65.983, 0.837, None),
    (-2.261, 0.379, 1.5438),
    (9.132, 0.3, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.282, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12687694B2/embodiment-2")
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
