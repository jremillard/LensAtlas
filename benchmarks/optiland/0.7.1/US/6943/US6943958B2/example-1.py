"""Zoom lens, 12 elements, 11.21 to 21.57 mm, f/2.85 to 3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.56  # no value depends on it

POSITIONS = {  # d12, d23, d26
    1: (29.52601, 30.74933, 0.00027),
    2: (11.92308, 39.35719, 0.000413),
    3: (1.70262, 48.97985, 0.00063),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.1929, 3.5604e-05, -8.7009e-10, 2.2597e-10, -8.9735e-13),
    19: (-2.5703, -1.6964e-07, 2.9944e-08, 3.6253e-10, -3.2098e-12),
    20: (-1.1772, 2.7778e-05, 1.653e-08, -1.3383e-10, 0.0),
}  # fmt: skip


def rows(d12, d23, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (39.5894, 2.75, 1.7725),  # 1
        (19.2336, 4.1319, None),
        (23.4925, 2.9, 1.8061),
        (12.5636, 9.3097, None),
        (-298.3827, 1.8, 1.8044),  # 5
        (43.4758, 5.3592, None),
        (57.7472, 4.32, 1.7552),
        (-57.7472, 4.8012, None),
        (-43.5463, 1.7, 1.883),
        (-625.1817, 0.1, None),  # 10
        (70.6025, 2.8, 1.78472),
        (250.1754, d12, None),
        (INF, 1.0, None),
        (28.5691, 3.4441, 1.57099),
        (-62.3093, 6.7403, None),  # 15
        (-108.7751, 3.1918, 1.48749),
        (-16.8629, 1.66, 1.83481),
        (419.5895, 0.4519, None),
        (31.3057, 9.29, 1.58313),
        (-25.4261, 0.2606, None),  # 20
        (-43.7765, 1.37, 1.8044),
        (24.0803, 7.243, 1.48749),
        (-18.7623, d23, None),
        (INF, 4.65, 1.51633),
        (INF, 1.0, None),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943958B2/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
