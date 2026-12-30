"""Endoscope objective, 6 elements, 1 mm, f/6.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.23287, -0.0083235),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2195, 1.769),  # 1
    (INF, 0.1098, None),
    (2.2137, 0.2744, 1.8061),
    (0.4281, 0.2195, None),
    (INF, 0.7695, 1.8061),  # 5
    (INF, 2.0845, 1.8061),
    (-1.2562, 0.1647, None),
    (1.9566, 1.0154, 1.60311),
    (-0.9929, 0.2195, 1.84666),
    (-4.8679, 0.2744, None),  # 10
    (-0.8676, 0.3293, 1.84666),
    (-33.1108, 0.1482, None),
    (1.8412, 0.5982, 1.6516),
    (-2.9468, 1.298305, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5005957A/embodiment-15")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))
