"""Camera lens, 9 elements, 55 mm, f/0.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.0307e-06, -1.1829e-09, -1.7579e-12, 9.666e-16),
    13: (0.0, -4.0644e-06, 1.1557e-09, 4.9239e-13, 2.6701e-15),
    15: (0.0, 1.0679e-05, -1.0148e-08, 5.5799e-11, -5.8334e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.7316, 10.9029, 1.7725),  # 1
    (203.2469, 2.9986, None),
    (48.583, 8.7861, 1.74077),
    (23.9871, 10.7579, None),
    (-104.8031, 2.4, 1.60342),  # 5
    (30.3023, 9.8, 1.7725),
    (-299.2414, 1.5, None),
    (INF, 4.1709, None),
    (-79.2846, 2.4, 1.65446),
    (38.0304, 9.836, 1.7725),  # 10
    (-90.4049, 0.5, None),
    (46.7892, 7.377, 1.7725),
    (-556.082, 5.9994, None),
    (127.9066, 8.6543, 1.788),
    (22213.411, 5.7342, None),  # 15
    (-35.7596, 2.4, 1.5569),
    (679.564, 6.982656, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-8")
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
