"""Wide-angle end part of a holographic pattern projector, 442 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.901756, 1.00587e-05, 1.26275e-07, -9.18333e-10, 2.41528e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.9858, 2.1, 1.71594),  # 1
    (-10.9808, 0.8313, None),
    (-7.2475, 2.2, 1.71594),
    (-4.5262, 0.508, None),
    (-8.1303, 1.8, 1.71594),  # 5
    (-25.7159, 2.3619, None),
    (-3.38, 1.8, 1.71594),
    (-69.3526, 4.3461, None),
    (-5.4986, 1.8, 1.439141),
    (-13.66506, 5.6694, None),  # 10
    (-9.6672, 2.5, 1.507149),
    (-14.5, 12.5, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5642209A/tail-442nm")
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
