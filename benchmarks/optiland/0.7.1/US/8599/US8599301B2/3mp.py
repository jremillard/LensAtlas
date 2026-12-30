"""Camera lens molded in layers on a glass plate, 4.9 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.0, -0.001746, 0.001419, -0.001244),
    2: (0.0, 0.0, -0.01517, -0.002777, 0.007544),
    3: (0.0, -0.1162, 0.01292, -0.0376, 0.05075),
    4: (0.0, 0.0, -0.04789, -0.002327, -0.006977),
    5: (0.0, 0.0, -0.007803, -0.003196, 0.0009558),
    8: (0.0, 0.0, -0.03542, -0.004762, -0.001991),
    9: (0.0, 0.0, 0.0223, -0.01528, 0.002399),
    10: (0.0, 0.0, -0.0141, 0.001866, 0.000669),
    11: (0.0, 0.0, -0.01908, -0.002251, 0.000475),
    12: (0.0, 0.0, -0.00048, 0.00165, 0.0003881),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.646978, 0.7431315, 1.37),  # 1
    (2.97575, 0.5756877, 1.62),
    (1.855751, 1.06786, 1.37),
    (3.479259, 0.2, 1.62),
    (9.857028, 0.059, None),  # 5
    (INF, 0.2, 1.52),
    (INF, 0.23, None),
    (-9.140551, 1.418134, 1.62),
    (-3.892207, 0.2, 1.37),
    (-3.874526, 0.1, 1.62),  # 10
    (3.712696, 1.04, 1.37),
    (-2.743629, 0.4709611, 1.62),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599301B2/3mp")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
