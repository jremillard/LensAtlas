"""Camera lens, 7 elements, 10.39 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    8: (0.0, 0.00731285, -0.0215591, 0.0205408, -0.0145344, 0.00498873, -0.000645412, 0.0, 0.0),
    9: (0.0, 0.00684598, -0.0138627, 0.0126489, -0.00794143, 0.00230518, -0.000215749, 0.0, 0.0),
    10: (-18.311, -0.004506, -0.0128739, 0.0151074, -0.00660464, 0.00145049, -0.000138472, 0.0, 5.89377e-07),
    11: (-4.49148, 0.0387383, -0.047851, 0.0275181, -0.00942635, 0.0018921, -0.000174438, 0.0, 6.95369e-07),
    12: (-53.8183, 0.0516366, -0.035953, 0.0129027, -0.00336121, 0.000649569, -8.55245e-05, 6.80215e-06, -2.45687e-07),
    13: (-22.5124, 0.0155469, -0.0220658, 0.0134176, -0.00543967, 0.00138383, -0.000211458, 1.77223e-05, -6.20841e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.182, 0.26, 1.5927),  # 1
    (7.573, 1.16, 1.91082),
    (-15.973, 0.36, None),
    (INF, 0.95, None),
    (5.201, 1.28, 1.8707),  # 5
    (-11.975, 0.18, 1.76182),
    (4.561, 0.76, None),
    (-85.757, 0.61, 1.535),
    (-3646.869, 1.98, None),
    (-4.133, 1.32, 1.535),  # 10
    (-3.726, 0.08, None),
    (6.434, 1.79, 1.535),
    (8.046, 4.827713, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12256135B2/example-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
