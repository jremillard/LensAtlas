"""Camera lens, 13 elements, 1 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    20: (-1.0, 0.11375238, -0.091802926),
    21: (-1.0, -0.044713009, -0.064523482),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.06439, 0.102379, 1.62299),  # 1
    (1.2375, 0.440991, None),
    (10.38196, 0.125732, 1.66846),
    (2.10356, 0.262269, None),
    (-9.76062, 0.201702, 1.74555),  # 5
    (-2.47073, 0.005522, None),
    (2.54629, 0.084891, 1.54834),
    (1.11281, 0.620145, None),
    (-1.18498, 0.10796, 1.65843),
    (-2.0736, 0.016611, None),  # 10
    (7.38277, 0.494227, 1.45818),
    (-1.4912, 0.003862, None),
    (1.7186, 0.524953, 1.744),
    (-8.7979, 0.042897, None),
    (2.5224, 0.164345, 1.5981),  # 15
    (2.42654, 0.345369, None),
    (-2.2615, 0.212701, 1.62109),
    (-1.87031, 0.067369, 1.80518),
    (0.99891, 0.280335, 1.62059),
    (7.52353, 0.141992, None),  # 20
    (-12.94667, 0.167916, 1.744),
    (-3.2119, 0.015969, None),
    (7.0216, 0.239763, 1.78742),
    (-1.72219, 1.3745, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-12")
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
