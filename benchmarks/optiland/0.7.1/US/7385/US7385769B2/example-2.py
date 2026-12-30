"""Close-up lens with a prism, 4 elements, 0.633 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.031  # no value depends on it
DISTANCE = 5.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0351603, -0.00198452, 0.0, 0.0),
    7: (0.0, -0.195001, 0.00145796, 0.0, 0.0),
    8: (0.0, -0.0220193, 0.0072395, -0.0061838, 0.00875043),
    10: (0.0, 0.0981131, 0.00415516, -0.0151055, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.659, 1.0, 1.7859),  # 1
    (1.803, 1.92, None),
    (-4.433, 1.7, 1.52542),
    (INF, 1.69, 1.52542),
    (-12.356, 0.2, None),  # 5
    (INF, 0.56, None),
    (-8.014, 1.7, 1.52542),
    (-1.338, 0.2, None),
    (2.431, 1.2, 1.52542),
    (87.556, 0.67, None),  # 10
    (INF, 0.5, 1.51633),
    (INF, 0.47, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7385769B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["f_860nm"] = None  # this program cannot calculate it
print(json.dumps(out))
