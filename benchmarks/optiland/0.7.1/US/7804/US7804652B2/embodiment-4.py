"""US7804652B2/embodiment-4: zoom lens, 19 elements, 17.5 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23
EPD = 17.5 / 4.1

ASPHERES = {  # surface: conic constant, A4, A6, A8
    6: (0.0, 2.3425e-05, -5.5109e-08, 1.3114e-10),
    29: (0.0, -1.9525e-05, -9.1623e-09, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (285.09, 1.8, (1.84666, 23.8)),  # 1
    (96.239, 5.19, (1.713, 53.9)),
    (3559.161, 0.1, None),
    (49.493, 5.49, (1.7725, 49.6)),
    (106.028, 3.1, None),  # 5
    (199.217, 0.1, (1.527, 43.7)),
    (94.524, 1.2, (1.804, 46.6)),
    (14.703, 5.47, None),
    (-91.784, 1.0, (1.804, 46.6)),
    (40.312, 1.27, None),  # 10
    (-792.605, 0.9, (1.834, 37.2)),
    (72.794, 0.15, None),
    (30.191, 6.49, (1.5927, 35.3)),
    (-30.191, 1.04, None),
    (-18.411, 1.0, (1.804, 46.6)),  # 15
    (1216.028, 2.3, (1.78472, 25.7)),
    (-33.13, 16.92, None),
    (48.029, 3.67, (1.56732, 42.8)),
    (-29.724, 0.1, None),
    (32.462, 4.53, (1.58913, 61.2)),  # 20
    (-22.857, 1.0, (1.80518, 25.4)),
    (212.245, 1.41, None),
    (INF, 2.56, None),  # 23: stop
    (-31.431, 2.8, (1.84666, 23.8)),
    (-14.123, 1.0, (1.804, 46.6)),  # 25
    (1587.5, 13.39, None),
    (43.935, 4.56, (1.48749, 70.2)),
    (-33.898, 0.1, None),
    (-7107.317, 0.1, (1.52972, 42.7)),
    (-206.329, 1.0, (1.80518, 25.4)),  # 30
    (35.46, 5.23, (1.48749, 70.2)),
    (-33.899, 39.04, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7804652B2/embodiment-4")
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
