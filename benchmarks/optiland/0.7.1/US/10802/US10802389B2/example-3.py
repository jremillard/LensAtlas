"""Projection system with a curved mirror, 9 lenses, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.19  # no value depends on it

POSITIONS = {  # d15, d17, d19, d22
    1: (36.943, 13.827, 38.0, -501.0),
    2: (36.268, 14.034, 38.469, -409.664),
    3: (37.671, 13.621, 37.478, -663.764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -5.9708e-05, -1.6195e-08, 1.8765e-10, 0.0, 0.0),
    17: (0.0, -6.0203e-05, 8.553e-08, 3.1464e-11, 0.0, 0.0),
    18: (-2.85691, 4.2131e-05, -5.5173e-08, 2.0957e-11, -2.8394e-14, 0.0),
    19: (0.0, 4.1817e-05, -1.4187e-07, 2.502e-10, -2.8674e-13, 1.3545e-16),
    22: (-3.48045, -1.1907e-06, 3.2218e-10, -6.5789e-14, 7.5755e-18, -3.7027e-22),
}  # fmt: skip


def rows(d15, d17, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 26.82, 1.51633),  # 1
        (INF, 1.0, None),
        (4427.571, 5.554, 1.90366),
        (-35.191, 3.14, None),
        (36.643, 9.351, 1.497),  # 5
        (-21.214, 1.2, 1.90366),
        (26.325, 0.1, None),
        (18.47, 7.0, 1.48749),
        (-43.236, 2.383, None),
        (21.997, 8.5, 1.72825),  # 10
        (-14.0, 1.1, 1.90366),
        (20.667, 8.072, None),
        (INF, 7.0, None),
        (-427.198, 5.0, 1.6228),
        (-22.902, d15, None),  # 15
        (50.0, 4.0, 1.53116),
        (315.178, d17, None),
        (-22.379, 3.0, 1.53116),
        (-135.485, d19, None),
        (INF, 83.0, None),  # 20
        (INF, 69.0, None),
        (-53.792, d22, "mirror"),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10802389B2/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
