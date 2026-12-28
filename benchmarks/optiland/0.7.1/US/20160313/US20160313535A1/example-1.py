"""US20160313535A1/example-1: camera lens, 10 elements, 27.74 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 27.74 / 3.61

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (0.0, -0.000176791, -2.65273e-06, 7.81442e-09, -6.68614e-10),
    17: (0.0, -7.23379e-05, -1.23764e-08, -2.58452e-09, 1.02225e-10),
    18: (0.0, 6.10927e-05, 1.3072e-07, -2.33941e-09, 1.12506e-10),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-197.665, 0.5, (1.58313, 59.5)),  # 1
    (8.009, 3.03, None),
    (34.792, 1.84, (1.80518, 25.4)),
    (-34.792, 2.55, None),
    (-39.399, 1.22, (1.7725, 49.6)),  # 5
    (-24.094, 1.67, None),
    (-23.519, 0.6, (1.95375, 32.3)),
    (82.44, 0.95, None),
    (INF, 1.9, None),
    (INF, 0.61, None),  # 10: stop
    (16.94, 5.23, (1.51823, 58.9)),
    (-16.94, 2.75, None),
    (-12.932, 0.65, (1.90366, 31.3)),
    (-143.739, 0.15, None),
    (26.215, 4.23, (1.497, 81.5)),  # 15
    (-18.292, 0.15, None),
    (64.432, 2.97, (1.58313, 59.5)),
    (-17.234, 0.29, None),
    (INF, 0.94, None),
    (51.516, 1.22, (1.95906, 17.5)),  # 20
    (332.148, 0.45, (1.83481, 42.7)),
    (16.99, 29.28, None),
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 12.28, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20160313535A1/example-1")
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
