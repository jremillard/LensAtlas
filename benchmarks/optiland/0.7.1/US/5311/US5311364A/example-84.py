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
    7: (-0.030037, 8.6279e-06, -4.95073e-08, 2.57278e-10, -2.2613e-12),
    8: (4.422731, -7.6797e-07, -1.47281e-08, -1.34642e-10, 1.0502e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.154, 6.809, 1.816),  # 1
    (142.983, 1.986, 1.83321),
    (38.918, 0.1, None),
    (13.585, 2.715, 1.847),
    (9.929, 10.269, None),  # 5
    (-10.626, 2.446, 1.847),
    (-14.966, 0.1, None),
    (-100.48, 2.242, 1.79016),
    (118.795, 5.573, 1.81963),
    (-20.103, 29.564, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.04208041, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-84")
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
