"""Camera lens, 9 elements, 85 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -8.12983e-07, -1.01491e-09, 2.41503e-12, -2.18565e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (185.977, 2.36, 1.84666),  # 1
    (1560.254, 0.2, None),
    (47.954, 7.17, 1.56907),
    (1255.15, 0.15, None),
    (32.139, 7.6, 1.56907),  # 5
    (226.918, 0.15, None),
    (369.606, 1.88, 1.71736),
    (27.048, 8.52, None),
    (INF, 3.82, None),
    (-72.482, 2.06, 1.84666),  # 10
    (-38.716, 1.34, 1.53172),
    (37.918, 16.56, None),
    (-226.944, 1.64, 1.71736),
    (34.288, 11.2, 1.804),
    (-820.164, 0.49, None),  # 15
    (70.556, 5.53, 1.83481),
    (-118.727, 42.34, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8427762B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
