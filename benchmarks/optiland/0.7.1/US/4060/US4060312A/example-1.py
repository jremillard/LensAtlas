"""Copier lens that the light passes twice, 189 mm, F/5, with a mirror at the back. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -2.646862e-06, -7.556268e-10, 4.878519e-13, 4.075874e-17, -7.304585e-21),
    6: (0.0, -2.679504e-06, -6.145071e-10, 6.152593e-13, 4.487892e-17, -1.148999e-20),
    10: (0.0, -2.679504e-06, -6.145071e-10, 6.152593e-13, 4.487892e-17, -1.148999e-20),
    11: (0.0, -2.646862e-06, -7.556268e-10, 4.878519e-13, 4.075874e-17, -7.304585e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 5.969, 1.522),  # 1
    (INF, 0.254, None),
    (339.3694, 7.8486, 1.755),
    (204.9399, 0.5842, None),
    (104.149144, 8.2296, 1.49),  # 5
    (101.964236, 21.7424, None),
    (238.887, 4.2164, 1.589),
    (-994.791, -4.2164, "mirror"),
    (238.887, -21.7424, None),
    (101.964236, -8.2296, 1.49),  # 10
    (104.149144, -0.5842, None),
    (204.9399, -7.8486, 1.755),
    (339.3694, -0.254, None),
    (INF, -5.969, 1.522),
    (INF, -343.7763, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4060312A/example-1")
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
out["f"] = focal_length(lens)
print(json.dumps(out))
