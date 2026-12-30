"""Camera lens, 4 elements, 1 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.00058, 0.43921, -0.739, 1.9954, -1.2459),
    4: (0.06193, 0.49801, -1.185, 3.3501, -3.014),
    7: (0.00038, -0.14781, 4.3575, -2.2179, -7.0543),
    8: (-0.19681, 0.43212, 1.7543, -3.9582, 16.421),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.5945, 0.1562, 1.51823),  # 1
    (0.9375, 0.1562, None),
    (3.5022, 0.714, 1.7433),
    (-1.0881, 0.658, None),
    (12.6054, 0.1339, 1.9229),  # 5
    (2.4901, 0.0335, None),
    (13.1652, 0.7656, 1.497),
    (-0.6009, 0.9371, None),
    (INF, 0.2901, 1.5168),
    (INF, 0.045513, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747816B2/embodiment-2")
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
