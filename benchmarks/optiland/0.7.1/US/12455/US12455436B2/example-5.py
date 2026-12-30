"""Wide-angle lens, 4 elements, 0.567 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.028  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-23.3781, 0.266512, -0.271827, 0.163073, -0.0562573, 0.00888364, -0.000273299),
    4: (-2.2384, 2.57897, -4.6687, 32.7975, -109.736, -28.6011, 264.759),
    5: (-2.86036, 7.35985, -54.6684, 412.57, -1918.27, 3990.88, -3648.44),
    8: (-57.8612, 3.28238, -41.619, 346.096, -1627.14, 3940.66, -3815.56),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.8573, 0.15, 1.63244),  # 1
    (INF, 0.3, 1.5168),
    (INF, 0.059, 1.5229),
    (0.3037, 0.34, None),
    (0.3037, 0.415, 1.5229),  # 5
    (INF, 0.3, 1.5168),
    (INF, 0.085, None),
    (0.8009, 0.154, 1.5229),
    (INF, 0.3, 1.5168),
    (INF, 0.537, 1.5168),  # 10
    (INF, 0.020386, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12455436B2/example-5")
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
