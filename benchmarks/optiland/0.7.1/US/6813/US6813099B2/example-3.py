"""Miniature camera lens, 4 elements, 5.309 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-3.6947, -0.0200408, 0.00593561, 0.000522016, -0.000238137, 0.0),
    4: (-0.846375, -0.0202564, 0.0162756, -0.00414965, 0.000666591, 0.0),
    5: (-0.81056, 0.063171, 0.00041453, 0.0043047, -0.0023821, 0.0003813),
    6: (-0.46969, 0.015016, 0.009944, -0.0023305, 0.00039258, -2.8634e-05),
    7: (-8.06986, -0.0122203, -0.00110253, 0.000297022, -1.61617e-05, -1.33104e-06),
    8: (-4.9542, -0.0149047, 0.000729589, -0.000284963, 4.02284e-05, -2.14994e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.227, 1.27, 1.6968),  # 1
    (-87.05, 0.44, None),
    (-3.364, 1.4, 1.525),
    (-1.626, 0.35, None),
    (-1.021, 0.9, 1.583),  # 5
    (-2.147, 0.1, None),
    (2.462, 1.1, 1.525),
    (2.283, 1.0, None),
    (INF, 0.3, 1.51633),
    (INF, 0.508379, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813099B2/example-3")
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
print(json.dumps(out))
