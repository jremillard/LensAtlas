"""Folded eyepiece with relay lens for a head-mounted display, field 90 degrees, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.54  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.0666e-06, 6.31963e-10, -1.18029e-12, 9.63897e-16),
    5: (0.0, 1.0666e-06, 6.31963e-10, -1.18029e-12, 9.63897e-16),
    6: (0.0, -1.19331e-05, 6.1335e-08, -6.024e-11, 1.34171e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 17.5, None),  # 1
    (INF, 17.5, 1.493),
    (-54.643, -17.5, "mirror"),
    (INF, 17.5, "mirror"),
    (-54.643, 2.5, None),  # 5
    (-37.912, 26.439, 1.7985),
    (-34.068, 2.987, None),
    (-19.161, 1.1, 1.6668),
    (45.313, 4.098, None),
    (302.586, 18.62, 1.85),  # 10
    (-30.597, 0.1, None),
    (42.335, 26.447, 1.7545),
    (-33.823, 0.934, None),
    (-30.075, 1.0, 1.7985),
    (-204.302, 16.383, None),  # 15
    (20.19, 7.965, 1.7545),
    (-50.025, 0.129, None),
    (-46.853, 23.698, 1.8469),
    (INF, 0.1, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366400B1/example-3")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
