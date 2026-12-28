"""US8970966B2/example-1: camera lens, 6 elements, 45 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 45 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    11: (0.0, 1.1494e-05, -4.619e-08, 1.2748e-09, -2.1883e-11, 1.4551e-13),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.432, 3.44, (1.83481, 42.7)),  # 1
    (209.304, 1.2, (1.62004, 36.3)),
    (12.815, 0.44, None),
    (14.204, 2.39, (1.83481, 42.7)),
    (17.605, 2.83, None),  # 5
    (INF, 3.35, None),  # 6: stop
    (-14.284, 1.0, (1.72825, 28.5)),
    (456.136, 2.28, (1.83481, 42.7)),
    (-29.737, 0.32, None),
    (-105.914, 2.75, (1.83481, 42.7)),  # 10
    (-20.244, 37.99, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8970966B2/example-1")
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
