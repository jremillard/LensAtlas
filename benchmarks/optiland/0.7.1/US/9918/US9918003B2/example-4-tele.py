"""Camera lens, 6 elements, 15 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-19.2634, -0.000282433, 3.81416e-06),
    2: (90.0, 0.000323423, 2.68125e-06),
    3: (-0.8608, 0.00263313, 4.15438e-05),
    4: (-28.6471, 0.000810119, 2.03306e-06),
    5: (9.11794, 0.00504006, 0.000254023),
    6: (73.8599, 0.00281749, 0.000563571),
    8: (-0.857667, -0.00365406, -0.000484007),
    9: (-0.226017, -0.00368837, -0.00137027),
    10: (16.5894, 0.00255538, 1.45887e-05),
    11: (9.21247, 0.000290663, -7.09973e-06),
    12: (-7.20764, -0.00110889, -5.90829e-05),
    13: (8.94495, -0.00328402, -4.17715e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (32.268, 1.3, 1.62041),  # 1
    (-51.647, 3.16, None),
    (5.7, 1.4, 1.5924),
    (-12.8, 0.6, None),
    (-9.999, 0.8, 1.80518),  # 5
    (191.283, 0.1, None),
    (INF, 0.1, None),
    (5.214, 1.2, 1.64),
    (2.487, 2.94, None),
    (18.649, 1.8, 1.5924),  # 10
    (26.555, 0.5, None),
    (8.399, 1.0, 1.84666),
    (11.838, 2.864331, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9918003B2/example-4-tele")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
