"""Camera lens, 3 elements, 1 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.409, -0.585, 11.23, -60.7, 865.2),
    2: (9.71, 2.65, -152.9, -376.0, 562000.0),
    4: (0.394, 5.911, -841.1, 82000.0, -2550000.0),
    5: (-0.2256, 9.19, 2.86, 146.4, 3230.0),
    6: (25.4, 0.0943, 2.392, 14.2, -50.4),
    7: (-79.0, -4.337, 18.2, -41.3, 139.2),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.351, 0.2977, 1.525),  # 1
    (0.608, 0.0263, None),
    (INF, 0.0643, None),
    (-0.3, 0.2768, 1.525),
    (-0.267, 0.0266, None),  # 5
    (2.751, 0.2097, 1.525),
    (1.122, 0.2814, None),
    (INF, 0.1328, 1.5),
    (INF, 0.1, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989947B2/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_L1"] = None  # this program cannot calculate it
out["f_L2"] = None  # this program cannot calculate it
out["f_L3"] = None  # this program cannot calculate it
print(json.dumps(out))
