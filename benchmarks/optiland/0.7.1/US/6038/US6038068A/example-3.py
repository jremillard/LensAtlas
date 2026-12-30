"""US6038068A, example 3: lens for the prime focus of an 8.2 m telescope. Optiland 0.7.1.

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
    1: (-1.00835, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 9.2431e-10, -1.0334e-19, -1.6536e-19, -2.8329e-29),
    12: (0.0, -5.7514e-10, -3.3456e-14, -9.7217e-19, -1.3405e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-30000.0, -14211.98754, "mirror"),  # 1
    (-325.03089, -56.0, 1.51633),
    (-318.86167, -381.51365, None),
    (-13552.38382, -16.0, 1.51633),
    (-221.89367, -68.26377, None),  # 5
    (INF, -30.0, 1.603419),
    (900.0, -14.0, 1.603112),
    (INF, -9.65481, None),
    (-1202.74976, -15.0, 1.62004),
    (-454.94325, -30.07215, 1.51633),  # 10
    (5719.60207, -1.0, None),
    (-297.48663, -46.46515, 1.496998),
    (1235.65592, -165.0, None),
    (INF, -15.0, 1.51633),
    (INF, -0.4553504, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038068A/example-3")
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
