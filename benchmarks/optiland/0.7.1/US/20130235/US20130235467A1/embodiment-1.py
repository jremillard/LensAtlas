"""US20130235467A1/embodiment-1: fisheye lens, 7 elements, 10.33 mm, f/3.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 10.33 / 3.64

ASPHERES = {  # surface: conic constant, A4, A6
    10: (0.0, 8.556577e-05, 1.478136e-06),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.231, 1.0, (1.618, 63.4)),  # 1
    (8, 4.6, None),
    (15.601, 0.6, (1.72916, 54.7)),
    (5.896, 2.07, None),
    (11.044, 3.36, (1.6727, 32.2)),  # 5
    (-6.559, 0.7, (1.8045, 39.6)),
    (37.781, 2.0, None),
    (INF, 2.0, None),  # 8: stop
    (54.473, 3.5, (1.58913, 61.1)),
    (-8.703, 1.21, None),  # 10
    (-107.312, 3.5, (1.59349, 67)),
    (-7.6, 1.4, (1.84666, 23.8)),
    (-15.743, 21.76, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20130235467A1/embodiment-1")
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
