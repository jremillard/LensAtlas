"""Wide-angle lens, 4 elements, 1.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.079  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-19.6802, -0.0096468, -0.00039733, -6.7023e-06, 2.5686e-06, 1.4748e-07, 1.1937e-06, -1.8927e-06, -1.9258e-06, -1.9175e-06),
    3: (-0.2302, -0.067844, 0.0039678, -4.009e-05, 3.4002e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-90.0, -0.12596, 0.0092042, 0.0016879, -0.0011578, -9.9911e-05, -2.2714e-05, -5.0478e-05, -2.5938e-05, -5.9761e-06),
    5: (-5.6492, -0.15763, 0.0059155, -0.003762, -0.0017863, -0.00046201, -0.00038001, -7.9468e-05, -2.3448e-05, 8.1695e-06),
    6: (5.4273, 0.16765, 0.0093403, 0.0040136, -0.00031805, -0.00074632, -0.00027469, 0.00014804, -2.8639e-06, -4.3517e-05),
    7: (-0.9672, 0.1468, 0.019285, 0.022374, 0.0033265, 0.001431, -0.00053777, -0.00045581, -0.00029797, -5.8711e-05),
    8: (-1.1437, -0.96995, 0.13341, -0.014441, 0.0055383, -0.0016218, -0.0021634, 5.005e-05, -2.9696e-05, -2.8773e-05),
    9: (-2.9706, -0.82284, 0.1016, -0.029286, 0.0071527, -0.0061766, -0.0031779, -0.00015304, -0.00053999, 0.00048761),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0113, None),  # 1
    (12.0218, 0.34, 1.55),
    (-2.3768, 0.1274, None),
    (2.2578, 0.23, 1.67),
    (1.8146, 0.1433, None),  # 5
    (-2.5383, 0.7723, 1.55),
    (-0.5967, 0.03, None),
    (0.9783, 0.33, 1.64),
    (0.4885, 0.4505, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.2796, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12117669B2/example-1")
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
