"""Document scanner lens, 3 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 616.7  # of the object

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 8.964586e-07, -1.044664e-09),
    4: (0.0, 7.495504e-06, 2.095095e-08),
    6: (0.0, -1.259628e-05, -3.020963e-08),
    7: (0.0, -6.511991e-06, -3.239343e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (32.61, 13.36, 1.7802),  # 1
    (280.1, 0.13, None),
    (346.67, 5.52, 1.5882),
    (22.66, 6.71, None),
    (INF, 0.82, None),  # 5
    (-59.76, 13.59, 1.4923),
    (-29.9, 91.60208, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6624953B2/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
