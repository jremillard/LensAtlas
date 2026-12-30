"""Camera lens, 3 elements, 3.89 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.27284, -0.014602, 0.018137, -0.0050404, -0.0018991),
    4: (-10.373, -0.006192, 0.0038074, -0.00034704, -7.1533e-05),
    5: (-0.43765, -3.8381e-05, 0.0050146, -0.0016226, 0.00023966),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.618, 3.65, 1.583),  # 1
    (1.656, 1.4, None),
    (INF, 0.8, None),
    (4.889, 2.15, 1.491),
    (-2.105, 4.4, None),  # 5
    (INF, 0.55, 1.52),
    (INF, 1.231834, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5812327A/embodiment-1")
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
