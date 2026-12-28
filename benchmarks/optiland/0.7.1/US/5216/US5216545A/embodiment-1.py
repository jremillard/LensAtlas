"""US5216545A/embodiment-1: microscope objective, 4 elements, 26.15 mm, NA 0.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.799

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -8.4862e-05, -1.9214e-07, -1.119e-08, 1.7943e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.862, 3.0, 1.48749),  # 1
    (-21.9835, 1.2, 1.78472),
    (-116.5857, 9.7926, None),
    (23.5156, 3.0, 1.72),
    (-16.9161, 10.2016, 1.51728),  # 5
    (5.6821, 11.1497, None),
    (INF, -6.42563, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US5216545A/embodiment-1")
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
