"""Wide-angle lens, 3 elements, 0.42 mm, f/3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.021  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-96.3042, 0.01271, 4.6288, -41.264, 166.2, -330.66, 264.18),
    2: (-0.958655, 5.4523, -94.771, 4818.8, -69616.0, 427310.0, 0.0),
    4: (-0.958098, -3.0031, 136.82, -5934.5, 126320.0, -1196000.0, 0.0),
    5: (-0.790378, 18.239, -339.65, 6796.2, -128000.0, 1418600.0, -7298600.0),
    6: (-1.68259, 28.64, -1091.2, 26059.0, -526870.0, 6387600.0, -39565000.0),
    7: (-99.0, 10.47, -160.71, 1539.6, -10780.0, 52523.0, -123340.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.8213, 0.143, 1.534),  # 1
    (0.3323, 0.461, None),
    (INF, 0.067, None),
    (0.3699, 0.336, 1.544),
    (-0.2527, 0.11, None),  # 5
    (-0.2998, 0.268, 1.697),
    (-1.4846, 0.15, None),
    (INF, 0.1, 1.517),
    (INF, 0.1391, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12838420B2/embodiment-6")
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
