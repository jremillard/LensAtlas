"""Projection lens for flat display panels, wide angle. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it
DISTANCE = 599.367  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 6.23856e-07, 3.81828e-10, 1.184364e-12, 1.094879e-16, -4.929732e-19, 2.753405e-22),
    2: (-1.0, 3.167735e-06, -2.052266e-09, -7.71805e-12, -5.983693e-15, 1.775379e-16, -2.343006e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (67.717, 6.0, 1.491738),  # 1
    (19.0387, 22.51327, None),
    (-121.8806, 2.5, 1.617998),
    (19.0748, 31.20149, None),
    (INF, 25.0, None),  # 5
    (34.9195, 3.0, 1.74949),
    (-765.9801, 1.0, None),
    (INF, 12.03295, None),
    (INF, 4.84309, None),
    (INF, 4.2, None),  # 10
    (-58.0139, 5.5, 1.496998),
    (-12.1448, 1.2, 1.834803),
    (73.8194, 0.7, None),
    (28.6152, 6.6, 1.516328),
    (-23.2712, 0.2, None),  # 15
    (1156.768, 1.2, 1.78798),
    (15.5959, 8.4, 1.496998),
    (-34.4229, 0.2, None),
    (23.5315, 6.0, 1.48749),
    (-71.5408, 6.0, None),  # 20
    (INF, 23.0, 1.5168),
    (INF, 5.5, None),
    (INF, 3.0, 1.5094),
    (INF, 0.48285, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230770B2/example-6d")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
