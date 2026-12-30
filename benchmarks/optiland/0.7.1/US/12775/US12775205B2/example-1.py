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
    22: (0.1051849, 2.049492e-06, -4.12751e-10, 2.052322e-13, -5.492764e-17, 8.652296e-21),
    28: (-4.789571, -2.943985e-08, 1.922612e-12, -8.387132e-17, 2.160308e-21, -2.42962e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 25.75, 1.51633),  # 1
    (INF, 3.306682, None),
    (-528.38781, 6.0, 1.986125),
    (-53.59618, 0.1, None),
    (36.16025, 6.593978, 1.913041),  # 5
    (102.64785, 11.898469, None),
    (360.09349, 2.303687, 1.986125),
    (23.69596, 10.97066, 1.486555),
    (-43.41655, 31.906933, None),
    (39.61222, 7.0, 1.611109),  # 10
    (-110.42307, 14.196605, None),
    (-107.62425, 3.384629, 1.917513),
    (52.74696, 4.002725, None),
    (59.79382, 6.739074, 1.797855),
    (-64.89773, 4.086216, None),  # 15
    (-29.8544, 6.54754, 1.938332),
    (-50.82914, 72.91977, None),
    (275.26448, 8.0, 1.849076),
    (1396.48188, 38.982077, None),
    (-448.48764, 19.0, 1.637611),  # 20
    (-187.55816, 25.392163, None),
    (-64.43464, -25.392163, "mirror"),
    (-187.55816, -19.0, 1.637611),
    (-448.48764, -38.982077, None),
    (1396.48188, 38.982077, "mirror"),  # 25
    (-448.48764, 19.0, 1.637611),
    (-187.55816, 49.210956, None),
    (53.46671, -155.0, "mirror"),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12775205B2/example-1")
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
