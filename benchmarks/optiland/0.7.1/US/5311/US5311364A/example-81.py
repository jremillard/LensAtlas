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
    5: (0.003293, 1.16906e-06, -1.54676e-08, -4.61742e-10, 7.43398e-12),
    10: (-0.00791, 3.68268e-07, -9.54707e-10, -2.60274e-12, -9.36492e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.094, 7.03, 1.816),  # 1
    (112.988, 2.143, 1.84383),
    (34.773, 0.365, None),
    (13.451, 2.327, 1.847),
    (9.97, 10.171, None),  # 5
    (-8.765, 1.887, 1.83693),
    (-11.218, 0.381, None),
    (-86.648, 2.185, 1.83795),
    (132.868, 5.528, 1.81834),
    (-20.548, 27.535, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.156146, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-81")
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
