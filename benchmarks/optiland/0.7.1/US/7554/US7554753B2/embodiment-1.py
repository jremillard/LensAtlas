"""US7554753B2/embodiment-1: fisheye lens, 9 elements, 10 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 10 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    1: (0.0, -3.78755e-05, -4.60162e-07, 1.48948e-10),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.23704, 2.77778, (1.5168, 64.103)),  # 1
    (12.2218, 4.27778, None),
    (25.90845, 1.75926, (1.5168, 64.103)),
    (6.49838, 2.42593, None),
    (29.40826, 1.85185, (1.620409, 60.14)),  # 5
    (5.03538, 2.77778, (1.6727, 32.17)),
    (11.16088, 1.2963, None),
    (INF, 0.37037, None),  # 8: stop
    (38.92748, 5.46296, (1.603001, 65.416)),
    (-10.38628, 1.85185, None),  # 10
    (-66.43942, 3.7037, (1.744, 45.001)),
    (-16.66667, 1.85185, (1.7552, 27.613)),
    (16.04655, 9.62963, (1.60311, 60.645)),
    (-14.98036, 0.37037, None),
    (16.05721, 11.11111, (1.5168, 64.103)),  # 15
    (65.29879, 4.0, None),
    (INF, 4.3694, (1.5168, 64.103)),
    (INF, 2.67944, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7554753B2/embodiment-1")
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
