"""Plastic telephoto lens for an instant camera, 3 elements, 130.8 mm, f/9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (11285.0, 8.37307e-06, 1.04888e-08, 6.38986e-11, -2.64424e-12),
    3: (-5.2793, 1.1531e-06, 2.90117e-08, 4.17062e-11, 6.16814e-13),
    4: (-0.12882, -2.72215e-06, -2.80119e-07, -1.1406e-09, 7.25802e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.93057, 5.4356, 1.49),  # 1
    (1298.55544, 0.9398, None),
    (-95.14182, 1.778, 1.59),
    (16.93883, 2.8702, None),
    (38.96741, 2.54, 1.59),  # 5
    (-129.28971, 115.8478, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4105308A/example-3")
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
out["back_focus"] = focus(lens)
print(json.dumps(out))
