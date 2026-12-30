"""Folded eyepiece with relay lens for a head-mounted display, field 90 degrees, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.21787e-06, 5.9342e-10, -1.07595e-12, 1.00643e-15),
    5: (0.0, 1.21787e-06, 5.9342e-10, -1.07595e-12, 1.00643e-15),
    6: (0.0, -1.17105e-05, 1.07602e-07, -3.51782e-10, 7.34469e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 17.5, None),  # 1
    (1312.556, 17.5, 1.493),
    (-55.466, -17.5, "mirror"),
    (1312.556, 17.5, "mirror"),
    (-55.466, 2.5, None),  # 5
    (-50.363, 23.171, 1.7985),
    (-46.639, 1.905, None),
    (-18.492, 1.0, 1.6774),
    (47.231, 1.656, None),
    (-106.781, 19.968, 1.85),  # 10
    (-30.1, 0.1, None),
    (37.898, 28.0, 1.7545),
    (-39.152, 3.416, None),
    (-27.349, 1.0, 1.7985),
    (-48.314, 10.43, None),  # 15
    (23.648, 7.112, 1.6174),
    (-27.552, 0.1, None),
    (-26.817, 26.142, 1.8266),
    (-43.707, 6.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366400B1/example-4")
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
