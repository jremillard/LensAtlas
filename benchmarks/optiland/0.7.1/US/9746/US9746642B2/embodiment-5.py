"""Miniature camera lens, 5 elements, 3.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.44672, -0.016584, 0.0222, -0.15259, 0.14352, -0.044741, -0.060069),
    3: (-41.048, -0.022113, -0.079605, -0.013978, 0.059684, -0.10126, 0.047504),
    5: (-24.85, 0.037284, -0.023959, 0.023177, 0.021528, -0.031495, -0.0082438),
    6: (42.05, -0.1119, -0.064291, 0.18556, 0.050139, 0.053203, -0.036851),
    7: (-46.901, -0.14999, 0.0071868, 0.075621, -0.037601, 0.071974, -0.0075637),
    8: (-14.963, 0.003075, -0.09958, 0.016769, 0.0034815, 0.010492, -0.023377),
    9: (0.98654, 0.13864, -0.097041, 0.055711, -0.0042291, -0.0095983, 0.0051068),
    10: (-11.865, -0.11542, 0.014369, 0.0054561, -0.0008879, -0.00011056, 2.0545e-05),
    11: (-5.3232, -0.067483, 0.019416, -0.0050607, 0.00087905, -9.603e-05, 5.0612e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.14, None),  # 1
    (1.7319, 0.65, 1.5441),
    (-5.8821, 0.0827, None),
    (INF, 0.24, 1.6504),
    (3.1072, 0.2852, None),  # 5
    (-6.0222, 0.3664, 1.5441),
    (-2.6097, 0.2255, None),
    (-1.5235, 0.3683, 1.6504),
    (-1.9429, 0.4234, None),
    (1.7695, 0.7734, 1.5348),  # 10
    (1.2021, 0.2906, None),
    (INF, 0.11, 1.5168),
    (INF, 0.7116, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9746642B2/embodiment-5")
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
