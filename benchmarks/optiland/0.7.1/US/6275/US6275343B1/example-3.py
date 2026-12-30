"""Telecentric projector lens with prism, 16.7 mm F/3, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.84  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -4.4192e-06, -1.2036e-08, -9.9053e-13),
    5: (0.0, -5.291e-06, 5.324e-09, -4.9495e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (199.53, 3.1, 1.5168),  # 1
    (26.454, 8.3, None),
    (36.771, 4.4, 1.493),
    (19.034, 47.0, None),
    (63.951, 3.0, 1.80358),  # 5
    (-161.322, 0.2, None),
    (INF, 16.3, None),
    (-802.787, 2.2, 1.6815),
    (36.592, 2.4, None),
    (41.287, 6.3, 1.4931),  # 10
    (-35.859, 0.3, None),
    (-261.502, 2.4, 1.6815),
    (38.369, 2.4, None),
    (41.327, 7.2, 1.4931),
    (-41.327, 0.3, None),  # 15
    (242.124, 2.8, 1.6815),
    (32.204, 4.9, None),
    (84.571, 5.5, 1.4931),
    (-75.196, 0.3, None),
    (40.282, 7.0, 1.4931),  # 20
    (-156.717, 11.3, None),
    (INF, 32.0, 1.5168),
    (INF, 0.8295965, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6275343B1/example-3")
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
out["f_12"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))
