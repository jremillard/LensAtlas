"""Camera lens, 10 elements, 55 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.8172e-06, -8.8412e-10, -7.3022e-13, 4.2697e-16),
    14: (0.0, -4.2488e-06, 1.7953e-09, -3.8059e-12, 6.7781e-15),
    16: (0.0, 8.4055e-06, -1.1207e-09, 1.5575e-11, 1.8379e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (45.1179, 10.9176, 1.6968),  # 1
    (301.949, 0.1, None),
    (56.3954, 8.8298, 1.84666),
    (-184.3264, 2.4, 1.7552),
    (25.1449, 10.5528, None),  # 5
    (-112.2739, 2.4, 1.6668),
    (30.6778, 9.8, 1.7725),
    (-265.6339, 1.2313, None),
    (INF, 3.9422, None),
    (-98.7282, 2.4, 1.65446),  # 10
    (50.5378, 8.8278, 1.7725),
    (-91.0692, 0.1, None),
    (50.8728, 6.8935, 1.7725),
    (-1151.313, 9.7788, None),
    (83.7471, 7.8372, 1.7725),  # 15
    (1740.4237, 6.0231, None),
    (-33.778, 2.4, 1.58921),
    (1443.2031, 6.991157, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-10")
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
