"""Camera lens on a curved detector, second version, 1.55 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.0, 0.225, -0.4318, 0.6808, -0.02055),
    2: (0.0, 0.0, -1.061, 0.3197, 0.5032, -5.994),
    3: (0.0, 0.4526, -2.59, -6.733, 30.26, -61.37),
    4: (0.0, 0.8957, -1.11, -1.19, -0.6586, -51.21),
    5: (0.0, 0.0, 1.001, 11.47, -68.45, 104.9),
    6: (0.0, 0.0, -7.732, 39.18, -105.8, 120.9),
    7: (0.0, 0.5053, -0.3366, -3.796, 10.64, -8.267),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.86985, 0.26457, 1.37),  # 1
    (0.69585, 0.49044, 1.62),
    (0.59384, 0.09378, 1.37),
    (1.07192, 0.35286, 1.62),
    (1.89355, 0.68279, 1.37),  # 5
    (-1.2097, 0.14803, 1.62),
    (-54.165, 0.19532, 1.37),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599301B2/vga-o1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
lens = build(ROWS)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
