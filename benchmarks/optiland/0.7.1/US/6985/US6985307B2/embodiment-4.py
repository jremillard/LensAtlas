"""Camera lens, 3 elements, 6.52 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0027, 3.9e-05, 0.00024),
    2: (0.0, -0.01, 0.034, -0.038),
    5: (0.0, -0.0022, -0.043, 0.014),
    6: (0.0, -0.024, -0.0071, 0.0025),
    7: (0.0, -0.056, 0.0011, 0.00012),
    8: (0.0, -0.029, 0.0013, -8.9e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.4, 1.89, 1.525),  # 1
    (8.3, 0.11, None),
    (INF, 0.05, None),
    (INF, 0.42, None),
    (-2.43, 1.76, 1.525),  # 5
    (-2.77, 0.036, None),
    (5.3, 1.44, 1.525),
    (3.9, 1.1894, None),
    (INF, 0.5, 1.52),
    (INF, 1.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985307B2/embodiment-4")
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
