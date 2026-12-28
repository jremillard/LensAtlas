"""US5786942A/embodiment-1: zoom lens, 10 elements, 29 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 29 / 4

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-1.0, 6.66032e-06, 2.80034e-09, 1.09723e-11, -2.43096e-14),
}

ROWS = [  # radius, thickness, index
    (-900, 1.7, 1.60311),  # 1
    (20.698, 0.5, 1.5254),
    (17.567, 5.4, None),
    (28.98, 3.68, 1.84666),
    (41.2, 32.7, None),  # 5
    (105.52, 2.92, 1.72916),
    (-58.575, 0.1, None),
    (19.783, 5.08, 1.48749),
    (-128.547, 1.3, 1.81786),
    (64, 1.92, None),  # 10
    (INF, 1.13, None),  # 11: stop
    (-263.618, 1.58, 1.80518),
    (-64.516, 1.3, 1.6968),
    (52.387, 15.39, None),
    (-993.485, 3.78, 1.72916),  # 15
    (-25.674, 1.43, None),
    (-16.202, 1.3, 1.80518),
    (-21.88, 36.69, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5786942A/embodiment-1")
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
            material=IdealMaterial(glass) if glass else "air",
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
