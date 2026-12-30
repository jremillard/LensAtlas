"""Camera lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00026192748, 7.1600248e-05, -3.1777018e-05, -4.3788e-05),
    4: (0.0, 0.0090668609, 0.00012372975, -0.0014888306, 0.000733564),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.247, 1.2, 1.73),  # 1
    (2.1033, 1.1, None),
    (3.3522, 1.608, 1.63),
    (2.4726, 0.544, None),
    (INF, 0.1, None),  # 5
    (11.3807, 3.975, 1.88),
    (-3.5974, 0.08, None),
    (5.9336, 1.57, 1.76),
    (-3.4956, 0.0, None),
    (-3.4956, 1.067, 2.0),  # 10
    (-25.965, 0.5, None),
    (INF, 0.01, None),
    (INF, 0.3, 1.52),
    (INF, 2.0, None),
    (INF, 0.4, 1.52),  # 15
    (INF, 0.045, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10295800B2/table-1")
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
