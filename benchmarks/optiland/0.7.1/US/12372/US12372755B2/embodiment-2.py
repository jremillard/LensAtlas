"""Miniature camera lens, 5 elements, 1.89 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.76649, -0.15118, 2.7598, -26.274, 118.62, -279.68, 242.21, 0.0),
    3: (-97.812, -0.52312, -0.54997, 1.6335, -14.266, 42.738, -42.929, 0.0),
    4: (-99.8, -0.85069, 0.82069, -1.9075, -12.481, 88.885, -108.19, 0.0),
    5: (-38.021, 0.16772, -3.0907, 19.421, -70.73, 128.33, -88.563, 0.0),
    6: (-99.8, -0.28532, 0.53149, 101.51, 101.51, -342.42, 566.06, -363.16),
    7: (-33.049, -1.0015, 7.8493, -54.674, 196.42, -431.9, 555.7, -296.23),
    8: (-99.8, -0.4744, 3.953, -10.237, -13.929, 93.407, -136.49, 64.815),
    9: (-4.1194, -0.27328, 0.22742, 6.4478, -16.452, 16.057, -6.6481, 0.8073),
    10: (57.243, -0.73447, 0.21493, 1.6615, -2.2875, 1.1857, -0.21917, -0.0026677),
    11: (-5.3658, -0.56299, 0.8746, -1.0593, 0.87718, -0.48096, 0.15121, -0.019737),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.12, None),  # 1
    (1.058, 0.4, 1.54),
    (9.43, 0.1, None),
    (4.289, 0.18, 1.67),
    (1.732, 0.12, None),  # 5
    (2.652, 0.25, 1.54),
    (2.294, 0.1, None),
    (25.991, 0.41, 1.54),
    (-0.501, 0.04, None),
    (11.38, 0.29, 1.54),  # 10
    (0.471, 0.3, None),
    (INF, 0.21, 1.52),
    (INF, 0.21, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12372755B2/embodiment-2")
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
            material=IdealMaterial(index) if index else "air",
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
