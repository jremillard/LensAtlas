"""Projector lens for a reflecting display, f 28 mm, long back distance. Optiland 0.7.1.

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
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -2.99686e-06, 2.76652e-10, -2.6734e-12),
    15: (0.0, -2.07988e-06, 2.60358e-11, -1.30976e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (169.96419, 10.0, 1.493),  # 1
    (35.0897, 7.487588, None),
    (116.64822, 3.8, 1.7545),
    (35.94527, 7.22079, None),
    (145.22633, 10.0, 1.7985),  # 5
    (183.34358, 50.42772, None),
    (-1150.6159, 7.976524, 1.636072),
    (-61.60857, 27.350425, None),
    (INF, 29.006144, None),
    (-2064.89337, 12.505885, 1.509427),  # 10
    (-29.69479, 3.893375, 1.847209),
    (-85.56005, 23.514512, None),
    (-150.33264, 11.260397, 1.50574),
    (-52.79312, 0.1, None),
    (-188.19976, 10.583298, 1.493),  # 15
    (-51.15607, 80.000179, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6193376B1/tables-1-and-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
