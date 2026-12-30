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
    4: (-0.025593, -2.57314e-06, -3.09492e-09, 7.3653e-11, -3.8337e-12),
    8: (13.663905, -1.96136e-06, 8.14017e-09, -3.98388e-12, -1.90745e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.433, 6.416, 1.72916),  # 1
    (98.943, 2.611, 1.78472),
    (40.864, 0.1, None),
    (14.143, 3.002, 1.84666),
    (9.993, 10.218, None),  # 5
    (-9.139, 2.732, 1.74077),
    (-12.45, 0.1, None),
    (-118.62, 1.0, 1.68893),
    (73.106, 5.72, 1.72916),
    (-20.181, 26.8, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.144066, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-62")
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
