"""Projection television lens, 105.529 mm F/1.15, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5766.55, 1.64296e-07, 5.597e-11, -4.68452e-15, 2.94115e-19),
    2: (336.183, 2.60315e-07, 6.54447e-11, -6.51488e-15, 1.26936e-18),
    3: (-0.00286337, -3.94908e-08, 4.33918e-11, -1.30657e-14, 3.55685e-18),
    4: (-682.145, 4.70502e-07, 3.56131e-11, 4.9373e-15, 1.75131e-18),
    7: (-2.96204, -2.48603e-06, 4.33827e-10, -1.78309e-13, -3.32527e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4801.307, 6.9, 1.49383),  # 1
    (1312.813, 120.0, None),
    (84.412, 22.05, 1.49383),
    (1816.883, 12.68, None),
    (1902.01, 15.4, 1.59143),  # 5
    (-131.907, 88.24, None),
    (-66.876, 6.0, 1.49383),
    (INF, 3.9, 1.41),
    (INF, 11.1, 1.50701),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4704009A/embodiment-2")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
