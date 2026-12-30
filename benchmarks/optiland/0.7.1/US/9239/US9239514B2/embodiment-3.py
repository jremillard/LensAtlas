"""Camera lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.895, 0.0, 0.000106),
    4: (0.226, 0.000629, 8.85e-05),
    7: (-0.79, -0.000163, 2.62e-05),
    8: (-1.0, 0.00189, -2.22e-05),
    9: (-1.0, 0.00239, -7.58e-05),
    10: (0.591, -0.000493, -4.01e-05),
    11: (1.0, -0.000131, 8.32e-06),
    12: (-0.718, -2.17e-05, 4.45e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-161.3, 0.6, 1.53),  # 1
    (7.581, 3.596, None),
    (-5.814, 1.2, 1.61),
    (-5.043, 1.0, None),
    (INF, 0.3, 1.52),  # 5
    (INF, 1.5, None),
    (5.722, 2.219, 1.53),
    (-5.806, 0.774, None),
    (-9.461, 0.644, 1.61),
    (5.285, 2.25, None),  # 10
    (-28.253, 1.012, 1.53),
    (-6.229, 7.0, None),
    (INF, 0.5, 1.52),
    (INF, 3.907, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9239514B2/embodiment-3")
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
