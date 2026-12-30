"""Camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.099  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7
    14: (-8.804, 0.001938, 0.0, -0.0001807, 0.0, 1.49e-06),
    15: (-99.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.509, 0.901, 1.773),  # 1
    (4.71, 2.579, None),
    (21.005, 0.75, 1.744),
    (3.483, 2.901, None),
    (-5.561, 2.137, 1.487),  # 5
    (-8.948, 0.2, None),
    (6.861, 2.7, 1.808),
    (-40.197, 1.92, None),
    (INF, 0.1, None),
    (5.956, 1.727, 1.744),  # 10
    (-3.807, 0.0, None),
    (-3.807, 0.7, 1.986),
    (62.535, 1.743, None),
    (6.301, 1.497, 1.751),
    (-176.789, 0.209, None),  # 15
    (INF, 0.8, 1.517),
    (INF, 2.737, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12461338B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["bf"] = focus(lens)
print(json.dumps(out))
