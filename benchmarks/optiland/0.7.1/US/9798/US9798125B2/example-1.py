"""Projection system with a curved mirror, 12 lenses, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.18  # no value depends on it
DISTANCE = 9.5  # of the object

POSITIONS = {  # d17, d19, d22, d24, d25
    1: (11.1011, 3.4586, 12.0625, 117.6929, -501.0),
    2: (11.0121, 1.5, 13.8356, 117.9674, -408.8256),
    3: (11.3007, 5.4505, 10.1774, 117.3866, -666.7629),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    16: (-1.0, -4.6894e-05, -2.733e-07, 1.6516e-09, 0.0, 0.0, 0.0),
    17: (-0.203, -1.3556e-05, -3.5274e-07, 3.1715e-09, -1.1549e-11, 0.0, 0.0),
    23: (-9.0272, -1.1037e-05, 1.3936e-08, 2.4229e-12, -3.3407e-14, 3.0516e-18, 0.0),
    24: (0.0, -3.0151e-05, 3.9325e-08, -5.9215e-11, 5.8291e-14, -4.0833e-17, 1.1283e-20),
    25: (-0.9579, 5.9066e-08, 3.3754e-11, -4.3046e-14, 1.4013e-17, -2.2285e-21, 1.3575e-25),
}  # fmt: skip


def rows(d17, d19, d22, d24, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 25.97, 1.51633),  # 1
        (INF, 0.0, None),
        (43.564, 8.2, 1.618),
        (-40.412, 0.2, None),
        (46.11, 7.0, 1.497),  # 5
        (-26.518, 1.2, 1.90366),
        (-81.382, 0.2, None),
        (29.954, 5.0, 1.48749),
        (-32.009, 1.2, 1.90366),
        (26.176, 1.071, None),  # 10
        (19.093, 3.6, 1.53172),
        (-845.915, 10.0, None),
        (INF, 0.1, None),
        (25.212, 3.0, 1.84666),
        (-334.286, 3.844, None),  # 15
        (-74.924, 1.2, 1.8322),
        (21.528, d17, None),
        (196.447, 5.6, 1.85478),
        (-50.587, d19, None),
        (72.126, 12.0, 1.48749),  # 20
        (-32.404, 2.0, 1.84666),
        (-216.256, d22, None),
        (-37.853, 2.8, 1.53116),
        (44.599, d24, None),
        (-58.263, d25, "mirror"),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9798125B2/example-1")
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
