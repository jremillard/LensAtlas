"""US8970966B2/example-3: camera lens, 6 elements, 35 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 35 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    3: (0.0, -9.3583e-05, 2.6056e-06, -1.2162e-07, 1.9474e-09, -1.5434e-11),
    11: (0.0, 4.2878e-05, -7.3591e-07, 2.1396e-08, -2.498e-10, 1.1415e-12),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.11, 2.71, (1.816, 46.6)),  # 1
    (64.75, 1.2, (1.48749, 70.2)),
    (8.834, 1.58, None),
    (10.683, 5.01, (1.51823, 58.9)),
    (49.751, 2.23, None),  # 5
    (INF, 4.32, None),  # 6: stop
    (-10.553, 2.22, (1.84666, 23.8)),
    (-31.837, 1.82, (1.7725, 49.6)),
    (-19.871, 0.35, None),
    (-127.701, 3.57, (1.7725, 49.6)),  # 10
    (-14.96, 38.01, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8970966B2/example-3")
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
