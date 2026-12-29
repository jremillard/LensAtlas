"""US7154681B2/embodiment-1: camera lens, 4 elements, 8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # the stop is 0.699894 in front of it, no result depends on that
EPD = 8 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (-3.036816, 0.00712347, 0.00128251, -0.00039201, 2.74804e-05),
    5: (-1.27297, 0.0316559, -0.00206908, 0.000135497, -2.71882e-06),
    6: (-27424.34265, 0.0124892, -0.00307594, 0.000319345, -1.54128e-05),
    7: (-95.01316, 0.00138854, -0.000567442, 3.30566e-05, -1.00075e-06),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.93233, 2.6, (1.8042, 46.5)),  # 1: stop
    (-3.68278, 0.22, (1.8052, 25.5)),
    (-64.16896, 0.617214, None),
    (-2.26731, 1.48296, (1.53, 56)),
    (-2.85858, 0.834626, None),  # 5
    (-872.8189, 2.598194, (1.53, 56)),
    (11.89598, 0.643065, None),
    (INF, 0.55, (1.5168, 64.2)),
    (INF, 0.385585, None),
    (INF, 0.55, (1.5168, 64.2)),  # 10
    (INF, 0.385585, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7154681B2/embodiment-1")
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
