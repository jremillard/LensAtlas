"""Miniature camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2688, -0.03546, -0.443, 1.98, -3.605, -9.849, 41.06, -31.83, -7.537, -54.19),
    4: (5.34, 0.006522, -0.1058, 1.046, -2.184, -17.23, 57.47, 13.66, -30.19, -327.1),
    5: (-14.22, -0.4543, 0.4281, -5.903, 6.893, 17.8, -50.61, -30.4, -82.85, -239.5),
    8: (-1000.0, 0.07941, -0.0973, 0.03848, 0.002471, -0.008244, -0.001068, 0.001246, 0.0002664, -0.000122),
    9: (-3.343, 0.1334, -0.02671, -0.004747, 0.001237, 0.000867, -0.0001959, 0.0, 0.0, 0.0),
    12: (-1000.0, 0.1775, -0.3192, 0.1618, -0.01871, -0.006078, 0.0006973, 0.0002866, 2.898e-05, -1.947e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.929, 0.32, 1.507),  # 1
    (INF, 0.367, 1.565),
    (INF, 0.129, 1.574),
    (5.0, 0.4, None),
    (-5.074, 0.094, 1.574),  # 5
    (INF, 0.952, 1.487),
    (INF, 0.177, 1.574),
    (-162.583, 0.17, None),
    (-1.727, 0.05, 1.574),
    (INF, 0.3, 1.82),  # 10
    (INF, 0.17, 1.574),
    (5.722, 0.049, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8000037B2/table-3")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
