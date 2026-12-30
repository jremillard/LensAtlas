"""Wide-angle lens, 5 elements, 2.34 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, -0.011619, 0.0073113, -0.0049049, 0.00079842, -4.5532e-14, -1.0883e-15, -2.7234e-17),
    5: (0.0, -0.019859, -0.0046259, 0.001558, -0.00022089, 3.7275e-06, -1.0885e-15, -2.7236e-17),
    6: (0.0, -0.0089321, -0.00043339, -9.7024e-06, -3.9444e-05, -1.0257e-07, -2.6512e-07, -2.7215e-17),
    7: (0.0, -0.0029512, 9.8659e-06, -0.00017126, -3.4165e-05, 5.0359e-07, 9.2698e-08, -2.7307e-17),
    8: (0.0, 0.00062035, -0.0017352, -6.1179e-05, -2.0162e-05, 1.7676e-06, 9.1516e-08, -2.7386e-17),
    9: (0.0, 0.0066532, -0.00060848, -0.0001273, 2.0161e-05, -4.7935e-07, 4.1997e-08, -2.6684e-17),
    10: (0.0, -0.018662, 0.00097676, 0.00016342, -1.5844e-05, -8.1029e-07, 1.8927e-08, -3.6774e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.193, 1.0041, 1.53),  # 1
    (1.6409, 1.3855, None),
    (INF, 0.0535, None),
    (6.2758, 2.1493, 1.53),
    (-6.8984, 0.05, None),  # 5
    (2.716, 0.4456, 1.53),
    (3.2743, 0.7709, None),
    (3.5257, 0.7454, 1.53),
    (-29.3362, 0.0728, None),
    (3.0028, 1.746, 1.62),  # 10
    (4.2436, 0.827, None),
    (INF, 0.21, 1.52),
    (INF, 0.5399, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11226471B2/embodiment-5")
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
