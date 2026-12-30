"""Camera lens, 3 elements, 5.14 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.5332, 0.068829044, 0.0090912474, 0.0, 0.0),
    2: (0.2134, 0.049451715, -0.004898075, 0.044673608, 0.0),
    3: (0.0, -0.04145803, 0.0, 0.0, 0.0),
    4: (-1.9999, -0.013626111, 0.011434664, 0.0, 0.0),
    5: (0.0, -0.012213748, 0.0014568518, 0.0, 0.0),
    6: (0.0, -0.022967717, -0.0016858693, 0.00053348708, -8.8036611e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.648, 1.1, 1.589),  # 1
    (2.609, 0.67, None),
    (-4.722, 1.1, 1.525),
    (-1.692, 0.23, None),
    (-3.555, 0.71, 1.585),  # 5
    (17.433, 1.0, None),
    (INF, 0.5, 1.517),
    (INF, 0.6382631, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6987625B2/example-7")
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
