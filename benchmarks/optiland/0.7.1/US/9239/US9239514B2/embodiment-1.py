"""Camera lens, 4 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.196, -0.000749, 8.76e-05, -7.68e-05, 1.223e-05),
    5: (-1.0, -0.0027, -9.49e-05, 3.6e-05, -1.97e-07),
    6: (0.018, -0.00546, 0.00023, 9.25e-06, 2.33e-06),
    7: (-1.0, 0.0277, -0.00171, 5.44e-05, 5.66e-09),
    8: (-0.776, 0.0134, -6.89e-05, -5.07e-05, 2.37e-06),
    9: (-0.514, -0.00327, 0.000231, -1.16e-05, 2.65e-07),
    10: (-0.048, -0.0009, 0.000109, -4.19e-06, 1.11e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.01, 1.938, 1.53),  # 1
    (2.844, 1.626, None),
    (INF, 0.3, 1.52),
    (INF, 1.027, None),
    (6.894, 1.116, 1.53),  # 5
    (-7.518, 2.007, None),
    (-1.683, 1.615, 1.61),
    (-4.503, 0.08, None),
    (6.19, 2.798, 1.53),
    (-7.058, 6.0, None),  # 10
    (INF, 0.5, 1.52),
    (INF, 0.992, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9239514B2/embodiment-1")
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
