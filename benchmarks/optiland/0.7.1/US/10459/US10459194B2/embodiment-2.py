"""Infrared projection lens, 4 elements, 4.49 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.47373, 0.0058676, 0.15655, 0.058754, 0.098624, 0.0, 0.0),
    4: (-500.0, 0.48166, 1.3966, 0.19361, -3.5861, 0.0, 0.0),
    5: (11.269, 0.45659, 2.8239, 0.12858, -6.7087, -3.8747, 46.024),
    6: (-5.472, 0.61166, 2.3037, -4.2978, 37.456, 227.35, -694.18),
    7: (3.5847, -2.079, 12.453, -70.046, 845.22, -6906.2, 13841.0),
    8: (-2.3102, -0.11886, 10.168, 37.721, -76.68, -5337.4, 19116.0),
    9: (136.24, 0.017513, -0.76911, 4.3536, -6.9622, 8.1794, -7.2187),
    10: (-0.77606, -0.33955, 1.3941, -6.4229, 15.429, -17.176, 8.929),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.386, None),  # 1
    (INF, -0.386, None),
    (0.967, 0.628, 1.6809),
    (-11.955, 0.05, None),
    (2.521, 0.307, 1.6112),  # 5
    (0.84, 0.433, None),
    (-0.958, 0.209, 1.6112),
    (0.798, 0.613, None),
    (-24.441, 0.561, 1.6112),
    (-0.867, 0.509, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10459194B2/embodiment-2")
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
