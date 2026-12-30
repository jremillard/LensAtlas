"""Headset eyepiece, 4 elements, 23.37 to 22.86 mm. Optiland 0.7.1.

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

POSITIONS = {  # d5, d19
    1: (4.146, 3.831),
    2: (0.5, 7.477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-39.003, -4.5753e-06, 6.3327e-09, -2.7924e-11, -8.5008e-14, -2.6158e-16, -5.8357e-19, 2.5334e-21),
    3: (0.22815, -1.1909e-05, 5.0548e-08, -1.1527e-10, 1.2912e-14, 3.2351e-16, -1.6431e-19, -3.6462e-21),
    4: (0.0, 3.2665e-05, -1.4709e-09, 1.0219e-11, 2.2909e-14, 4.8941e-17, 6.5312e-20, -5.4035e-23),
    5: (0.0, -1.3739e-06, 1.3075e-08, -9.5546e-13, -9.9601e-15, -2.1086e-17, -1.408e-20, 3.4736e-23),
    10: (0.0, 1.0194e-05, -1.0112e-08, 1.0254e-12, 4.172e-15, -1.0619e-18, -6.7911e-21, 7.9595e-24),
    11: (-14.538, 1.1025e-07, -1.4534e-09, -2.2956e-13, 5.2677e-16, 4.1338e-19, -1.2806e-22, -3.5248e-25),
    12: (0.0, 1.0194e-05, -1.0112e-08, 1.0254e-12, 4.172e-15, -1.0619e-18, -6.7911e-21, 7.9595e-24),
    18: (0.0, 1.0194e-05, -1.0112e-08, 1.0254e-12, 4.172e-15, -1.0619e-18, -6.7911e-21, 7.9595e-24),
    19: (-14.538, 1.1025e-07, -1.4534e-09, -2.2956e-13, 5.2677e-16, 4.1338e-19, -1.2806e-22, -3.5248e-25),
}  # fmt: skip


def rows(d5, d19):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 12.0, None),  # 1
        (58.643, 10.0, 1.544),
        (-29.22, 0.3, None),
        (-22.755, 2.0, 1.657),
        (-95.81, d5, None),  # 5
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),
        (INF, 2.2, 1.657),
        (-199.744, 7.943, 1.544),  # 10
        (-80.509, -7.943, "mirror"),
        (-199.744, -2.2, 1.657),
        (INF, -0.1, 1.533),
        (INF, -0.1, 1.533),
        (INF, 0.1, "mirror"),  # 15
        (INF, 0.1, 1.533),
        (INF, 2.2, 1.657),
        (-199.744, 7.943, 1.544),
        (-80.509, d19, None),
        (INF, 0.1, 1.533),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12449660B2/embodiment-4")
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
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
