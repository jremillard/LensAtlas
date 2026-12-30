"""Projection system with three curved mirrors, 7 lenses, f/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.9239, 4.588e-08, 6.78e-12, -1.28e-16, -1.31e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (105.62, 6.38, 1.606),  # 1
    (-93.0, 7.5, None),
    (48.16, 3.12, 1.806),
    (28.44, 4.59, None),
    (27.44, 7.23, 1.497),  # 5
    (-26.76, 1.5, 1.883),
    (817.14, 12.69, None),
    (INF, 6.33, None),
    (-153.86, 4.01, 1.658),
    (-40.38, 1.61, None),  # 10
    (68.81, 7.0, 1.595),
    (-44.47, 6.0, None),
    (-33.38, 2.5, 1.806),
    (-137.88, 199.42, None),
    (-106.16, -167.3, "mirror"),  # 15
    (299.71, 122.01, "mirror"),
    (336.66, -364.2, "mirror"),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079579B2/example-4")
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
