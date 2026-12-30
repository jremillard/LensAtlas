"""Wide projection lens with a folding mirror, 10 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it
DISTANCE = 580.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-38.766129, -1.866192e-08, 9.526963e-13, -2.852074e-17, 4.292796e-22, -2.327975e-27),
    5: (-0.663836, -3.00057e-05, 2.916595e-07, -2.135367e-09, 6.889318e-12, -1.00563e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (185.294, 0.0, "mirror"),  # 1
    (INF, -50.0, None),
    (-42.797, -3.0, 1.62296),
    (-22.0, -3.5, 1.491756),
    (-10.062, -31.968, None),  # 5
    (-267.259, -1.5, 1.7725),
    (-6.135, -5.2, 1.62004),
    (25.162, -1.5, 1.7725),
    (38.12, -4.719, None),
    (33.5482, -1.8, 1.713),  # 10
    (656.534, -0.812, None),
    (34.162, -4.33, 1.497),
    (12.895, -0.147, None),
    (-110.286, -7.906, 1.497),
    (17.386, -0.147, None),  # 15
    (-77.574, -8.937, 1.497),
    (16.662, -1.6, 1.80518),
    (119.663, -0.147, None),
    (-32.5, -5.22, 1.497),
    (234.781, -2.2, None),  # 20
    (INF, -18.486, 1.5168),
    (INF, -0.84, None),
    (INF, -1.05, 1.48749),
    (INF, -1.11, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7738190B2/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
