"""Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -2.1706e-05, -1.8356e-09, -8.3516e-10, -4.0244e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (55.255, 1.6, 1.6968),  # 1
    (13.315, 4.3, None),
    (218.535, 4.07, 1.84666),
    (-28.353, 0.1, None),
    (44.462, 3.07, 1.59551),  # 5
    (8.8, 2.65, None),
    (14.95, 7.13, 1.84666),
    (12.405, 5.91, None),
    (180.41, 13.48, 1.883),
    (-18.539, 0.1, None),  # 10
    (-215.383, 1.5, 1.84666),
    (13.326, 8.86, 1.804),
    (-42.042, 0.1, None),
    (13.265, 5.6, 1.6691),
    (154.652, 5.29, None),  # 15
    (INF, 6.0, 1.49782),
    (INF, 0.007734014, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513045A/table-5")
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
