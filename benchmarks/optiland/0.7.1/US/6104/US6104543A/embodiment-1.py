"""US6104543A/embodiment-1: eyepiece, 4 elements, 10.68 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10.68 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8
    4: (0.0, -0.0001701, 2.509e-06, -6.733e-08),
    6: (0.0, 0.0008816, -3.555e-05, 7.165e-07),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.552, 1.0, (1.78472, 25.7)),  # 1: stop
    (10.021, 5.9, (1.58913, 61.2)),
    (-11.576, 0.5, None),
    (8.291, 3.0, (1.49176, 57.4)),
    (9.687, 9.62, None),  # 5
    (9.793, 3.2, (1.49176, 57.4)),
    (7.272, -3.01, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6104543A/embodiment-1")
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
