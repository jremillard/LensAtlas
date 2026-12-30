"""Headset eyepiece, 3 elements, 18.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.91  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-5.3525, -6.9119e-06, -4.9302e-08, -8.7928e-11, -6.0233e-13, -1.6016e-15, 1.8562e-17, -8.8664e-20),
    3: (-7.5221, -7.6849e-06, -2.7343e-08, -1.0237e-10, -2.354e-13, -2.0726e-17, 1.6676e-18, -4.9534e-21),
    4: (-17.631, -7.9976e-08, 1.1354e-08, 9.2473e-12, -1.2075e-14, -5.7442e-17, -1.3546e-19, 3.1761e-22),
    9: (-30.407, -1.4962e-06, -8.2575e-10, -7.7597e-14, 4.5237e-15, -1.8839e-18, -4.6076e-20, 3.2783e-22),
    10: (-1.105, 3.5987e-07, 1.0984e-09, 2.3102e-12, 1.7381e-15, 2.8049e-18, 1.3546e-20, 2.7089e-23),
    11: (-30.407, -1.4962e-06, -8.2575e-10, -7.7597e-14, 4.5237e-15, -1.8839e-18, -4.6076e-20, 3.2783e-22),
    17: (-30.407, -1.4962e-06, -8.2575e-10, -7.7597e-14, 4.5237e-15, -1.8839e-18, -4.6076e-20, 3.2783e-22),
    18: (-1.105, 3.5987e-07, 1.0984e-09, 2.3102e-12, 1.7381e-15, 2.8049e-18, 1.3546e-20, 2.7089e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.0, None),  # 1
    (34.173, 6.274, 1.544),
    (42.937, 4.857, None),
    (110.714, 2.135, 1.544),
    (INF, 0.1, 1.533),  # 5
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),
    (INF, 1.89, None),
    (129.3, 7.063, 1.544),
    (-68.753, -7.063, "mirror"),  # 10
    (129.3, -1.89, None),
    (INF, -0.1, 1.533),
    (INF, -0.1, 1.533),
    (INF, 0.1, "mirror"),
    (INF, 0.1, 1.533),  # 15
    (INF, 1.89, None),
    (129.3, 7.063, 1.544),
    (-68.753, 2.28, None),
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12411334B2/embodiment-8")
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
