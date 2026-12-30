"""Digital still camera lens, 5 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.018986, -0.0029731, 0.000260021),
    3: (0.0, 0.00512444, -0.0159078, -0.0971925),
    9: (0.0, -0.0718366, 0.0184468, -0.00598903),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.74, 0.33, 1.772499),  # 1
    (1.338, 2.33, None),
    (1.161, 0.6, 1.567322),
    (-4.006, 0.33, None),
    (INF, 0.33, None),  # 5
    (-0.747, 0.23, 1.84666),
    (2.537, 0.83, 1.696797),
    (-1.207, 0.07, None),
    (1.832, 0.8, 1.563839),
    (-3.531, 0.17, None),  # 10
    (INF, 1.13, 1.51633),
    (INF, 0.42, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236521B1/example-5")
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
