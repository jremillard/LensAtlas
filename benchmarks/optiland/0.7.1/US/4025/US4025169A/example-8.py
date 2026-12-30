"""Camera lens, 13 elements, 1 mm, f/1.33. Optiland 0.7.1.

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
    24: (-1.0, -0.044054084, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.336, 0.1309, 1.623),  # 1
    (1.432, 0.3686, None),
    (4.212, 0.1366, 1.624),
    (1.728, 0.3222, None),
    (-9.305, 0.214, 1.641),  # 5
    (-2.823, 0.0196, None),
    (5.893, 0.0878, 1.713),
    (1.108, 0.4851, None),
    (-0.989, 0.1188, 1.661),
    (-1.278, 0.1647, None),  # 10
    (4.887, 0.116, 1.788),
    (INF, 0.06819, None),
    (INF, 0.1788, 1.788),
    (-2.29, 0.18821, None),
    (1.89, 0.371, 1.744),  # 15
    (-13.2, 0.0096, None),
    (5.682, 0.1554, 1.795),
    (2.105, 0.661, None),
    (-3.121, 0.0648, 1.805),
    (1.179, 0.3147, 1.51),  # 20
    (-6.05, 0.0044, None),
    (9.305, 0.15, 1.72),
    (-3.606, 0.0052, None),
    (5.12012, 0.196, 1.788),
    (-2.547, 1.38445, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-8")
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
