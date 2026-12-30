"""Projection system with a curved mirror, 16 lenses, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.21  # no value depends on it
DISTANCE = 9.4  # of the object

POSITIONS = {  # d23, d25, d27, d29, d34
    1: (4.692, 4.291, 9.61, 9.12, -600.0),
    2: (3.0, 4.46, 10.03, 10.225, -477.42),
    3: (6.368, 4.135, 9.212, 8.0, -784.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (10.005, 2.3741e-05, -2.6694e-08, 7.3594e-11, -1.531e-12, 0.0, 0.0),
    28: (0.0, -2.3502e-05, 2.2486e-08, 9.1144e-13, -4.2273e-15, 0.0, 0.0),
    29: (0.0, -2.7373e-05, 2.772e-08, -1.2563e-11, 4.2123e-15, 0.0, 0.0),
    32: (3.286, 7.9229e-06, 8.1486e-09, -1.7567e-11, 1.1751e-14, -3.4034e-18, 0.0),
    33: (-1.0, -4.4919e-06, 1.4099e-08, -1.4126e-11, 4.2322e-15, 4.7746e-19, -5.0527e-22),
    34: (-1.0, -4.0047e-09, -1.1966e-11, -4.0663e-15, 1.0653e-18, -1.5807e-22, 8.2232e-27),
}  # fmt: skip


def rows(d23, d25, d27, d29, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 27.908, 1.51633),  # 1
        (INF, 0.0, None),
        (36.468, 7.2, 1.497),
        (-749.16, 0.2, None),
        (43.474, 7.8, 1.497),  # 5
        (-81.067, 0.2, None),
        (40.686, 9.6, 1.51633),
        (-26.047, 1.2, 1.90366),
        (50.879, 0.2, None),
        (20.617, 6.8, 1.51633),  # 10
        (-51.334, 1.6, 1.854),
        (47.828, 1.0, None),
        (27.572, 6.4, 1.54814),
        (-27.572, 0.967, None),
        (-59.872, 1.2, 1.7859),  # 15
        (30.662, 4.0, None),
        (INF, 6.661, None),
        (154.078, 4.6, 1.76182),
        (-34.791, 4.201, None),
        (69.233, 1.4, 1.79952),  # 20
        (37.52, 25.172, None),
        (50.763, 8.2, 1.58913),
        (261.834, d23, None),
        (257.567, 8.0, 1.6516),
        (-86.576, d25, None),  # 25
        (-65.44, 2.5, 1.80518),
        (-202.755, d27, None),
        (-83.004, 3.5, 1.53116),
        (160.357, d29, None),
        (-223.59, 2.8, 1.80518),  # 30
        (340.269, 2.0, None),
        (-91.539, 3.5, 1.53116),
        (136.964, 116.0, None),
        (-63.286, d34, "mirror"),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9671598B2/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
