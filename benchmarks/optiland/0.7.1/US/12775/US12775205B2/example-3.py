"""Ultra-short projection system with three mirrors, 125x, 80 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.072  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (61.66722, -3.115222e-07, 5.312844e-11, -1.756324e-14, 0.0, 0.0),
    22: (0.03383186, 1.809685e-06, -3.658264e-10, 2.037076e-13, -5.418827e-17, 7.93418e-21),
    25: (61.66722, -3.115222e-07, 5.312844e-11, -1.756324e-14, 0.0, 0.0),
    28: (-4.559562, -3.095255e-08, 1.835285e-12, -7.421759e-17, 1.78666e-21, -1.910778e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 25.75, 1.51633),  # 1
    (INF, 5.500921, None),
    (-66.02661, 6.0, 1.903658),
    (-35.31143, 0.1, None),
    (42.65748, 8.0, 1.969346),  # 5
    (-1169.06825, 13.341182, None),
    (-63.9783, 2.0, 1.986125),
    (33.87145, 10.217155, 1.47259),
    (-33.17772, 18.42209, None),
    (39.23909, 7.0, 1.438022),  # 10
    (-117.6582, 32.866322, None),
    (-28.56052, 6.702939, 1.88278),
    (-47.97692, 14.14839, None),
    (129.724, 7.0, 1.982136),
    (-362.02294, 9.107801, None),  # 15
    (-55.17402, 6.921911, 1.986125),
    (-71.36157, 67.992188, None),
    (289.0418, 8.0, 1.986125),
    (461.29891, 20.572641, None),
    (-241.32846, 19.0, 1.448364),  # 20
    (-135.63243, 60.926881, None),
    (-64.15676, -60.926881, "mirror"),
    (-135.63243, -19.0, 1.448364),
    (-241.32846, -20.572641, None),
    (461.29891, 20.572641, "mirror"),  # 25
    (-241.32846, 19.0, 1.448364),
    (-135.63243, 48.35646, None),
    (53.00842, -155.0, "mirror"),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12775205B2/example-3")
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
out["fM1"] = None  # this program cannot calculate it
out["fM2"] = None  # this program cannot calculate it
out["fM3"] = None  # this program cannot calculate it
print(json.dumps(out))
