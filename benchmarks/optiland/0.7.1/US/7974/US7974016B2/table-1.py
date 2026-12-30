"""Phone camera lens, 4 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-24.0, -0.04458, 0.052449, -0.47809, 0.795715, -1.41644, 1.328952),
    3: (-0.16, -0.11605, 0.081912, -0.20224, 0.301394, -0.24177, 0.019823),
    4: (-106.0, 0.033189, -0.04049, 0.10122, 0.005141, -0.04308, -0.00956),
    5: (0.04, -0.03956, -0.01768, 0.069187, -0.04504, 0.058038, -0.0456),
    6: (-4.8, -0.1605, 0.13024, 0.021009, -0.04462, 0.016977, -0.00028),
    7: (-2.9, -0.12311, 0.073594, 0.008079, 0.009181, -0.00369, -0.00111),
    8: (-9.5, -0.08519, 0.031995, -0.00626, -0.00052, 0.000431, -4.76e-05),
    9: (-7.0, -0.07875, 0.028392, -0.00941, 0.001919, -0.00024, 1.28e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.02, None),  # 1
    (3.22, 0.7, 1.515),
    (-2.13, 0.05, None),
    (4.6, 0.4, 1.632),
    (1.73, 0.75, None),  # 5
    (-1.03, 0.49, 1.525),
    (-0.89, 0.06, None),
    (1.79, 0.56, 1.525),
    (1.1, 0.63, None),
    (INF, 0.3, 1.517),  # 10
    (INF, 0.9378385, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7974016B2/table-1")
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
