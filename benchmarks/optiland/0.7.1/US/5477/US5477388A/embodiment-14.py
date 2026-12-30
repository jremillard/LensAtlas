"""Wide-angle lens, 11 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    2: (-0.688, 3.4757e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (320.261, 9.804, 1.77279),  # 1
    (73.529, 63.331, None),
    (281.045, 25.393, 1.80411),
    (84.479, 103.555, 1.60342),
    (-92.924, 13.072, 1.6968),  # 5
    (-2241.584, 0.654, None),
    (220.832, 36.601, 1.60342),
    (-466.738, 13.072, None),
    (1289.284, 27.451, 1.60342),
    (-67.218, 15.686, 1.77279),  # 10
    (-280.933, 13.072, None),
    (-1293.096, 19.551, 1.57501),
    (-71.895, 9.804, 1.80518),
    (494.693, 9.15, None),
    (-236.968, 20.915, 1.58913),  # 15
    (-90.196, 0.654, None),
    (1669.346, 23.529, 1.56384),
    (-162.792, 248.439, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477388A/embodiment-14")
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
