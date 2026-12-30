"""Projection zoom lens, 16 elements, 1 to 2.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d11, d14, d16, d26, d30
    1: (0.513, 2.936, 0.256, 0.411, 0.021, 0.0007227688),
    2: (0.212, 1.638, 1.249, 0.166, 0.871, -0.007383578),
    3: (0.163, 0.038, 1.663, 0.166, 2.107, -0.02681158),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.54123, -0.00623864, 0.34273, -0.181621, -0.0203048, 0.0380876, 0.00677609, -0.00638258, -0.00298989, 0.00201084, -9.51649e-05),
    2: (-1.86615, -0.000433948, 0.269552, -0.136321, -0.0244915, 0.0123757, 0.00894411, 0.00134887, -0.00180234, -0.000785928, 0.000295652),
    17: (0.0, 0.0, -0.176829, 0.0, -0.122854, 0.0, -0.232882, 0.0, -0.100256, 0.0, 0.0),
    18: (0.0, 0.0, -0.0795212, 0.0, -0.0653347, 0.0, -0.124811, 0.0, -0.0890628, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d11, d14, d16, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (-2.323, 0.238, 1.491),  # 1
        (-2.599, 0.094, None),
        (INF, 0.114, 1.8081),
        (4.645, 0.095, 1.618),
        (1.377, 0.734, None),  # 5
        (-2.288, 0.081, 1.497),
        (5.483, d7, None),
        (4.907, 0.376, 1.62),
        (-4.545, 0.01, None),
        (9.576, 0.195, 1.699),  # 10
        (-12.726, d11, None),
        (3.201, 0.199, 1.5955),
        (-2.959, 0.068, 1.8052),
        (-5.317, d14, None),
        (-1.962, 0.06, 1.804),  # 15
        (64.1, d16, None),
        (-2.947, 0.293, 1.5686),
        (-1.274, 0.009, None),
        (-9.729, 0.064, 1.804),
        (1.611, 0.447, 1.497),  # 20
        (-1.402, 0.039, None),
        (-1.226, 0.072, 1.8061),
        (23.886, 0.319, 1.497),
        (-2.062, 0.01, None),
        (14.472, 0.529, 1.497),  # 25
        (-1.567, d26, None),
        (6.945, 0.167, 1.8052),
        (INF, 2.275, None),
        (INF, 1.716, 1.5163),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8179606B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
