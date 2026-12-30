"""Camera lens, 3 elements, 5.428 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0036, 0.00063, 0.00078),
    2: (0.0, -0.019, 0.092, -0.13),
    5: (0.0, -0.0038, -0.085, 0.01),
    6: (0.0, -0.035, -0.013, 0.0065),
    7: (0.0, -0.08, -0.00034, 0.00127),
    8: (0.0, -0.043, 0.0017, -0.00011),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.0, 1.58, 1.525),  # 1
    (6.92, 0.09, None),
    (INF, 0.05, None),
    (INF, 0.34, None),
    (-2.02, 1.47, 1.525),  # 5
    (-2.3, 0.03, None),
    (4.42, 1.2, 1.525),
    (3.25, 0.7659, None),
    (INF, 0.5, 1.52),
    (INF, 1.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985307B2/embodiment-3")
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
