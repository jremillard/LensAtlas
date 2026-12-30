"""Camera lens with a long-focus front part, 3 elements, 137 mm f/12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 7.19e-06, -6.08e-09, 7.81e-15, 5.02e-21, 0.0),
    3: (0.0, -3.55e-06, -5.06e-09, -1.11e-13, -8.85e-20, 0.0),
    6: (0.0, 4.72e-06, 1.3e-08, -7.29e-10, 6.39e-12, -2.13e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.59, 8.76, 1.4917),  # 1
    (88.41, 6.72, None),
    (61.39, 1.03, 1.592),
    (15.45, 4.12, None),
    (18.8, 3.16, 1.4917),  # 5
    (28.23, 101.8948, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4496223A/example-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_rear"] = focal_length(build(ROWS[4:6], first=5))
print(json.dumps(out))
