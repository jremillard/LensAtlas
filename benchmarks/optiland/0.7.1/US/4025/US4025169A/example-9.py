"""Camera lens, 12 elements, 1 mm, f/1.3. Optiland 0.7.1.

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
    11: (-1.0, -0.013904948, -0.0015325255),
    22: (-1.0, -0.044054084, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.325, 0.13, 1.62),  # 1
    (1.42, 0.3685, None),
    (4.2, 0.1367, 1.625),
    (1.8, 0.3322, None),
    (-8.0, 0.214, 1.67),  # 5
    (-3.0, 0.02, None),
    (6.0, 0.088, 1.713),
    (1.108, 0.4781, None),
    (-1.0, 0.12, 1.67),
    (-1.3, 0.165, None),  # 10
    (4.5, 0.4113, 1.788),
    (-2.429, 0.206, None),
    (1.83, 0.3833, 1.744),
    (-13.15, 0.01, None),
    (5.68, 0.155, 1.795),  # 15
    (2.107, 0.661, None),
    (-3.12, 0.062, 1.805),
    (1.3, 0.4247, 1.52),
    (-9.69, 0.0044, None),
    (9.69, 0.1695, 1.72),  # 20
    (-3.55, 0.004, None),
    (5.12, 0.19597, 1.788),
    (-2.5472, 1.38442, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-9")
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
