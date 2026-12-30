"""Camera lens, 4 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (2.213, -0.5704, 4.783, -62.39, 67.55, 549.2, 0.03605, -19190.0, 34920.0),
    2: (0.0, -0.235, 2.235, -45.84, 14.55, 1253.0, -814.0, -43650.0, -129800.0),
    4: (0.677, 1.047, -3.782, 55.16, 23.83, -778.5, -1080.0, 26640.0, -50280.0),
    5: (0.021, -0.05821, -18.62, 94.19, -15.08, -620.7, -103.3, 8253.0, -12460.0),
    6: (-6.977, -1.913, 4.037, 2.363, -6.904, -139.3, 19.33, 1637.0, -3258.0),
    7: (-0.3748, -1.61, -7.983, 12.64, 20.97, -109.6, -26.04, 369.0, -445.2),
    8: (-8.366, 2.543, -8.566, -24.27, 2.259, 79.81, 119.8, 47.33, -473.2),
    9: (-5.193, 1.798, -11.46, 10.6, -12.95, -8.499, 72.31, 106.7, -258.6),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.5371, 0.16244, 1.469689),  # 1
    (-1.8316, 0.01722, None),
    (INF, 0.24136, None),
    (-0.3687, 0.12928, 1.608166),
    (-0.9144, 0.01722, None),  # 5
    (0.424, 0.17937, 1.51081),
    (0.4216, 0.0501, None),
    (0.2767, 0.14684, 1.51081),
    (0.3235, 0.12054, None),
    (INF, 0.06888, 1.518249),  # 10
    (INF, 0.12192, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7345830B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
