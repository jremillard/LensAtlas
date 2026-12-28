"""US10191254B2/example-10: camera lens, 9 elements, 28.2 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 28.2 / 2.06

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    8: (0.0, -4.52e-06, -4.73e-08, 4.64e-10, -3.5e-13),
    9: (0.0, 1.82e-05, -6.29e-08, 5.57e-10, -6.15e-13),
    11: (0.0, -5.29e-05, 3.38e-07, -1.35e-09, 0.0),
    12: (0.0, -5.19e-05, 3.65e-07, -1.3e-09, -3.7e-12),
    13: (0.0, 0.0, 3.09e-07, -8.76e-10, 1.1e-12),
    14: (0.0, 2.68e-05, 2.47e-07, 0.0, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (72.567, 1.4, (1.487489, 70.4)),  # 1
    (15.271, 10.231, None),
    (-17.441, 0.8, (1.58144, 40.9)),
    (-1782.041, 0.2, None),
    (36.075, 1.0, (1.846663, 23.8)),  # 5
    (26.243, 6.348, (1.496997, 81.6)),
    (-27.198, 0.2, None),
    (33.775, 5.458, (1.772502, 49.5)),
    (-39.765, 2.3, None),
    (INF, 2.3, None),  # 10: stop
    (44.681, 1.0, (1.58313, 59.5)),
    (18.127, 8.871, None),
    (-44.784, 3.142, (1.58313, 59.5)),
    (-19.714, 2.428, None),
    (-137.164, 5.845, (1.496997, 81.6)),  # 15
    (-19.682, 5.367, None),
    (-32.556, 1.3, (1.846663, 23.8)),
    (250, 15.309, None),
    (INF, 2.5, (1.516798, 64.2)),
    (INF, 1.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US10191254B2/example-10")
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
