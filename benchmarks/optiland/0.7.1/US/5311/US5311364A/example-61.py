"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.017135, -1.85147e-06, 3.56325e-09, 7.12655e-11, -3.22025e-12),
    8: (3.481316, -7.35258e-07, 5.12661e-09, 8.60239e-12, 7.77872e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.207, 7.2, 1.816),  # 1
    (105.166, 2.423, 1.84666),
    (36.428, 0.248, None),
    (13.868, 2.341, 1.84666),
    (10.076, 10.121, None),  # 5
    (-9.021, 2.028, 1.84666),
    (-11.658, 0.146, None),
    (-90.122, 2.227, 1.84666),
    (178.173, 5.532, 1.816),
    (-20.484, 27.39, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.154884, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-61")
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
