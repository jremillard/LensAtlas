"""Headset eyepiece, 3 elements, 19.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.99  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-11.894, 6.6598e-05, -7.5449e-07, 4.3204e-09, -2.0618e-11, -1.059e-13, 1.0188e-15, 2.0165e-19, 7.1422e-22, -2.0311e-22),
    3: (90.0, -5.093e-05, -1.6412e-07, -5.4893e-10, -2.611e-12, -8.4544e-15, 7.4121e-18, 7.1377e-19, 6.5305e-23, -5.0571e-23),
    9: (0.0, 5.2297e-06, 1.7442e-08, -8.2624e-12, 2.7055e-13, -1.0573e-15, 9.4549e-19, -1.2703e-20, 0.0, 0.0),
    17: (0.0, 5.2297e-06, 1.7442e-08, -8.2624e-12, 2.7055e-13, -1.0573e-15, 9.4549e-19, -1.2703e-20, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.0, None),  # 1
    (24.533, 5.875, 1.544),
    (126.787, 4.805, None),
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),  # 5
    (INF, 0.1, 1.533),
    (INF, 4.413, 1.544),
    (-36.214, 1.891, 1.645),
    (-72.358, -1.891, "mirror"),
    (-36.214, -4.413, 1.544),  # 10
    (INF, -0.1, 1.533),
    (INF, -0.1, 1.533),
    (INF, 0.1, "mirror"),
    (INF, 0.1, 1.533),
    (INF, 4.413, 1.544),  # 15
    (-36.214, 1.891, 1.645),
    (-72.358, 6.516, None),
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12411334B2/embodiment-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
