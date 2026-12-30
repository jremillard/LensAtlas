"""Wide-angle lens, 4 elements, 1.29 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.8284, -1.5298, 2.7696, -3.8137, 3.6627, -2.2441, 0.76803, -0.11129, 0.0),
    2: (0.0, 1.2102, -1.7547, 1.1971, 26.924, -159.96, 444.65, -603.33, 310.29, 0.0),
    3: (0.0, -0.40935, 1.5143, -54.431, 638.12, -3840.8, 8833.9, 0.0, 0.0, 0.0),
    4: (-2.911, -0.33675, -5.8485, 91.612, -902.34, 5440.5, -20537.0, 47185.0, -60291.0, 32762.0),
    5: (-99.0, 0.2807, -1.4428, 6.5211, -22.062, 45.444, -54.447, 31.264, -2.4613, -3.1963),
    6: (-1.0, 0.8185, -3.3818, 9.2438, -8.7175, -15.138, 50.453, -58.298, 32.005, -6.9085),
    7: (0.0, -0.49718, -2.5831, 9.9428, -19.799, 24.918, -20.479, 9.95, -2.107, 0.0),
    8: (-1.5232, -1.1927, 1.9818, -2.3967, 2.096, -1.2879, 0.53023, -0.13558, 0.018707, -0.00098),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.774, 0.2989, 1.54),  # 1
    (4.2313, 0.6106, None),
    (6.5965, 0.5787, 1.55),
    (-1.3487, 0.2792, None),
    (4.429, 0.6898, 1.55),  # 5
    (-0.8826, 0.02, None),
    (1.6146, 0.365, 1.67),
    (0.6008, 0.3094, None),
    (INF, 0.21, 1.52),
    (INF, 0.3508, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12181633B2/embodiment-2")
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
