"""Lens for a wide band infrared camera, 5 elements, 45 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A6
    8: (-0.540489, -9.00348e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (70.13469, 10.361491, 2.25231),  # 1
    (428.74807, 8.75363, None),
    (-74.84234, 7.0, 2.5142),
    (1119.61689, 9.722352, None),
    (-55.63345, 7.0, 1.675088),  # 5
    (-80.09188, 1.862852, None),
    (-156.21943, 10.699702, 2.25231),
    (-61.1013, 1.277404, None),
    (54.69909, 8.092913, 2.25231),
    (164.07333, 6.697354, None),  # 10
    (INF, 3.0, 2.25231),
    (INF, 4.0, None),
    (INF, 3.0, 2.25231),
    (INF, 3.9, None),
    (INF, 19.1, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940224A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
