"""Date printing lens of a camera, 2 elements, 0.6x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.63  # no value depends on it
DISTANCE = 10.358  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, 0.0024044, -0.0019065, 0.00081215),
    4: (2.0, -0.012105, -0.0042911, 0.00085125),
    5: (0.0, 0.002881, -0.00034962, 0.00025709),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, None),  # 1
    (4.782, 9.4, 1.48993),
    (-5.358, 2.3, None),
    (-5.808, 3.6, 1.48993),
    (-2.563, 4.142655, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5721994A/embodiment-1-second-mode")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
