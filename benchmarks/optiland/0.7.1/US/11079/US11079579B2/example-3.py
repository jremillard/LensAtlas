"""Projection system with three curved mirrors, 8 lenses, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    13: (14.68, 1.616e-06, 8.492e-10),
    14: (-0.3806, 1.692e-07, -1.487e-09),
    17: (1.494, 3.147e-07, -4.813e-09),
    18: (-0.1119, -4.463e-08, -2.543e-09),
    19: (-1.044, 3.448e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 40.0, 1.516),  # 1
    (INF, 0.95, None),
    (61.06, 3.1, 1.713),
    (-129.4, 11.97, None),
    (38.17, 3.5, 1.606),  # 5
    (52.89, 7.52, None),
    (42.53, 6.27, 1.595),
    (-33.38, 1.49, 1.883),
    (37.82, 5.57, None),
    (INF, 7.12, None),  # 10
    (154.34, 4.36, 1.497),
    (-49.4, 7.1, None),
    (82.03, 7.41, 1.595),
    (-40.78, 5.23, None),
    (-25.18, 3.11, 1.883),  # 15
    (-55.6, 11.24, None),
    (-51.32, 4.75, 1.654),
    (-33.57, 204.98, None),
    (-86.27, -115.47, "mirror"),
    (242.44, 109.86, "mirror"),  # 20
    (300.61, -886.9, "mirror"),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079579B2/example-3")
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
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
