"""Miniature camera lens, 5 elements, 4.54 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3
    1: (0.19,),
    2: (0.278,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.38848, 0.229846, -0.179577, 0.27165, -0.197846, 0.0668855, 0.0217661),
    3: (-1.0, 0.054505, 0.072173, -0.218939, 0.420281, -0.0805981, -0.111609),
    4: (-20.797, 0.0393122, -0.0984031, 0.294058, -0.839057, 1.31077, -0.769226),
    5: (36.6321, 0.0421054, -0.0709929, 0.134132, -0.329086, 0.363578, -0.154035),
    6: (0.0, -0.0764127, -0.188312, 0.39823, -0.437268, 0.160962, 0.0),
    7: (0.0, -0.0789063, -0.108385, 0.12342, -0.0639774, 0.0187402, 0.0),
    8: (3.76848, 0.042979, 0.0343932, -0.211215, 0.312515, -0.169117, 0.0326241),
    9: (-4.08879, -0.105839, 0.131758, -0.114579, 0.0670933, -0.0175478, 0.00139828),
    10: (-25.6155, -0.0113495, -0.0293976, 0.0121378, -0.000798197, -0.000208022, 2.49826e-05),
    11: (-11.5474, -0.0428815, 0.0119212, -0.00578496, 0.00155903, -0.000208174, 1.10379e-05),
}  # fmt: skip


def rows(d3):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, -0.18, None),  # 1
        (1.569857, 0.603, 1.544),
        (22.936248, d3, None),
        (-8.520521, 0.73, 1.65),
        (6.537925, 0.43, None),  # 5
        (-13.992371, 0.272, 1.65),
        (-28.169268, 0.153, None),
        (-3.004038, 0.614, 1.544),
        (-1.189474, 0.51, None),
        (-4.650438, 0.593, 1.544),  # 10
        (2.358114, 0.6, None),
        (INF, 0.3, 1.516),
        (INF, 0.303, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369029B2/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
