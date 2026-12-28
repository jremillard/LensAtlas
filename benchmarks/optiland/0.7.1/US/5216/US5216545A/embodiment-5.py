"""US5216545A/embodiment-5: microscope objective, 6 elements, 1.857 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.3426

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0099651, -0.0012868, 0.00037135, -9.5746e-05),
    3: (0.0, -0.016471, 0.0017368, -0.00017202, 2.9363e-06),
    4: (0.0, -0.01297, 0.00094362, -3.0162e-05, -1.2043e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.5511, 0.82, 1.7725),  # 1
    (5.7858, 2.7769, 1.50137),
    (-5.5745, 1.5989, None),
    (2.5871, 3.31, 1.456),
    (-2.5034, 0.48, 1.74),  # 5
    (12.637, 0.11, None),
    (2.4527, 1.24, 1.883),
    (4.1829, 0.289, None),
    (1.135, 1.09, 1.883),
    (1.3109, 0.1644, None),  # 10
    (INF, 0.09316, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US5216545A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
            is_stop=i == min(STOP, len(rows)),
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
