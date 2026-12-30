"""Miniature camera lens, 6 elements, 4.23 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.1301656, -0.008619535, 0.03550011, -0.1017989, 0.1712208, -0.1667755, 0.08618011, -0.01886164),
    3: (21.74437, -0.03703819, -0.02310587, 0.1046523, -0.1708179, 0.1379851, -0.05760555, 0.008861338),
    4: (-6.271292, -0.1694624, 0.07226643, 0.001853093, 0.005894108, -0.05612144, 0.05499701, -0.01766574),
    5: (-2.46858, -0.1418493, 0.05458461, 0.06332113, -0.08833928, 0.03015506, 0.01404854, -0.008053149),
    6: (49.5, -0.03791333, 0.07466507, -0.2793029, 0.4628196, -0.4451158, 0.2234379, -0.04346541),
    7: (1.073744, -0.08413618, 0.3832199, -0.7022542, 0.7006457, -0.386471, 0.1107118, -0.01278436),
    8: (-1.131352, -0.007961701, 0.3376557, -0.6753816, 0.7159752, -0.4065482, 0.1183031, -0.01402624),
    9: (-0.1529491, 0.02963999, -0.006294817, 0.01812434, -0.01465104, 0.009938642, -0.003254295, 0.0003721011),
    10: (-2.183939, -0.02299094, -0.07738778, 0.07684856, -0.05478554, 0.02193696, -0.004482131, 0.0003658166),
    11: (-1.034849, -0.06288714, 0.001008038, -0.006417745, 0.004849101, -0.001352539, 0.0001630956, -7.187193e-06),
    12: (-15.86085, -0.2002712, 0.09136109, -0.01639575, 6.893237e-06, 0.0003746315, -4.496063e-05, 1.665291e-06),
    13: (-6.506765, -0.119075, 0.05321186, -0.01586379, 0.002742984, -0.0002466083, 8.86125e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.32256, None),  # 1
    (2.0681955505, 0.563519, 1.544503),
    (7.3337813912, 0.306777, None),
    (3.1243260029, 0.214295, 1.661172),
    (2.1513824455, 0.29974, None),  # 5
    (10.7816509555, 0.826979, 1.544503),
    (-2.3831621211, 0.1, None),
    (-1.4596546128, 0.576916, 1.61422),
    (-2.0490353604, 0.127602, None),
    (1.73829371, 0.336041, 1.544503),  # 10
    (1.6198250829, 0.542442, None),
    (2.346180745, 0.477012, 1.534809),
    (1.3399343912, 0.3, None),
    (INF, 0.15, 1.563),
    (INF, 0.675731, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11835687B2/example-1")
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
