"""US7855841B2/embodiment-1: zoom lens, 8 elements, 11.64 mm, f/2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 11.64 / 2.68

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    8: (-1e-06, -0.00139, 7.6e-05, -2.15e-05, 1.11e-06),
    9: (-1e-06, 0.00119, 0.000119, -2.96e-05, 2.06e-06),
    13: (-1e-06, -0.0118, 0.0047, -0.00172, 0.000256),
    14: (-1e-06, -0.0109, 0.00491, -0.00165, 0.000217),
    15: (-1e-06, 0.000338, -0.000151, 2.97e-05, -6.33e-07),
    16: (-1e-06, 0.00324, -0.00027, 2.19e-05, 5.09e-07),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (11, 0.5, (1.9036, 31.3)),  # 1
    (4.48, 1.75, None),
    (INF, 4.8, (1.9036, 31.3)),
    (INF, 0.383, None),
    (-13.2, 0.4, (1.67, 47.2)),  # 5
    (7.28, 1.35, (1.9229, 20.9)),
    (37.5, 0.5687, None),
    (4.0675, 1.6, (1.5891, 61.3)),
    (-25.543, 0.44, None),
    (8.24, 0.4, (1.9036, 31.3)),  # 10
    (2.84, 2.11, (1.5168, 64.2)),  # 11: stop
    (-8.16, 4.82663, None),
    (-15.052, 0.4, (1.5312, 56)),
    (3.6637, 4.87607, None),
    (-31.729, 1.6, (1.5312, 56)),  # 15
    (-4.337, 2.38, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7855841B2/embodiment-1")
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
