"""US7511898B2/embodiment-1: zoom lens, 12 elements, 1 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 1 / 3.3

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, -0.013404, 0.0095079, -0.009085, 0.0033926),
    6: (0.0, -0.011616, 0.010392, -0.0095378, 0.0035297),
    16: (0.0, 0.057415, 0.10849, 0.14397, 0.19766),
    17: (0.0, 0.093268, 0.12825, 0.11681, 0.40412),
    19: (0.0, -0.053911, 0.011819, 0.022487, 0.011698),
    24: (0.0, -0.033671, -0.020362, 0.004514, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.044, 0.13, (1.92286, 20.9)),  # 1
    (2.17, 0.483, None),
    (INF, 1.531, (1.90366, 31.3)),
    (INF, 0.033, None),
    (3.433, 0.371, (1.6935, 53.2)),  # 5
    (-8.825, 0.033, None),
    (3.328, 0.308, (1.497, 81.6)),
    (-10.487, 0.09, None),
    (1400.33, 0.072, (1.90366, 31.3)),
    (1.23, 0.193, None),  # 10
    (-4.156, 0.067, (1.72916, 54.7)),
    (0.984, 0.203, (1.92286, 20.9)),
    (-4.105, 0.072, None),
    (-1.72, 0.072, (1.84666, 23.8)),
    (7.6, 1.52, None),  # 15
    (2.447, 0.215, (1.58313, 59.5)),
    (-12.001, 0.033, None),
    (INF, 2.15, None),  # 18: stop
    (1.903, 0.371, (1.58313, 59.5)),
    (-0.917, 0.072, (1.8061, 33.3)),  # 20
    (-1.556, 0.93, None),
    (-6.974, 0.072, (2.0006, 25.5)),
    (1.51, 0.27, None),
    (1.553, 0.32, (1.48749, 70.4)),
    (-6.856, 0.499, None),  # 25
    (INF, 0.05, (1.5168, 64.2)),
    (INF, 0.391, None),
    (INF, 0.083, (1.55671, 58.6)),
    (INF, 0.1, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7511898B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
