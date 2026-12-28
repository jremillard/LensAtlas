"""US8670193B2/example-1: camera lens, 12 elements, 51.7 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 51.7 / 1.45

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    20: (0.0, -1.680935e-06, 1.974577e-09, -4.462444e-12, -1.904203e-15, 1.377903e-17),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (223.8486, 2.32, (1.56883, 56.36)),  # 1
    (44.7577, 21.39, None),
    (88.1828, 3.51, (1.816, 46.62)),
    (1228.5981, 2.4, (1.5927, 35.31)),
    (236.3357, 9.85, None),  # 5
    (90.1801, 5.0, (1.7725, 49.6)),
    (-1662.6736, 0.15, None),
    (36.0925, 10.3, (1.816, 46.62)),
    (-813.5864, 0.51, None),
    (-607.1973, 2.2, (1.72047, 34.7)),  # 10
    (25.8091, 6.77, None),
    (INF, 3.88, None),  # 12: stop
    (-46.7115, 1.9, (1.738, 32.26)),
    (34.467, 1.59, (1.62898, 19.35)),
    (51.2951, 10.8, (1.816, 46.62)),  # 15
    (-33.8333, 0.2, None),
    (-33.306, 1.8, (1.72047, 34.7)),
    (45.5544, 7.0, (1.816, 46.62)),
    (-84.2793, 0.15, None),
    (191.2213, 3.8, (1.816, 46.62)),  # 20
    (-106.1784, 42.3, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8670193B2/example-1")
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
