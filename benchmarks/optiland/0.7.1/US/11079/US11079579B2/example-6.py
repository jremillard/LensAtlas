"""Projection system with three curved mirrors, 7 lenses, f/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.5897, 2.728e-07, 7.19e-11, -1.618e-14, 1.765e-18),
    16: (-5.793, -1.411e-07, 3.076e-11, -2.764e-15, 1.107e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (50.03, 5.15, 1.583),  # 1
    (357.37, 11.64, None),
    (26.03, 8.0, 1.595),
    (612.87, 2.5, 1.728),
    (53.94, 3.05, None),  # 5
    (INF, 3.35, None),
    (61.17, 2.0, 1.72),
    (16.25, 10.0, 1.595),
    (-29.03, 4.0, None),
    (-14.6, 2.0, 1.772),  # 10
    (-23.22, 8.26, None),
    (-55.29, 6.43, 1.569),
    (-23.71, 85.81, None),
    (-68.63, -74.45, "mirror"),
    (208.85, 43.18, "mirror"),  # 15
    (154.66, -354.2, "mirror"),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079579B2/example-6")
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
