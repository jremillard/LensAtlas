"""US5315441A/embodiment-1: camera lens, 11 elements, 28.6 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 28.6 / 1.41

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    17: (0.974, 1.644e-05, 1.61e-08, 1.721e-11, -6.229e-14),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (66.23, 2.0, (1.5168, 64.1)),  # 1
    (25.126, 13.9, None),
    (89.207, 4.7, (1.77279, 49.4)),
    (-164.124, 0.1, None),
    (87.119, 1.5, (1.48749, 70.4)),  # 5
    (23.125, 7.9, None),
    (-49.577, 9.0, (1.5186, 69.9)),
    (-15.69, 1.5, (1.51454, 54.6)),
    (462.539, 0.2, None),
    (33.228, 9.0, (1.80411, 46.5)),  # 10
    (-85.405, 5.0, None),
    (INF, 7.55, None),  # 12: stop
    (-23.276, 3.6, (1.7481, 52.3)),
    (-19.731, 1.0, (1.7552, 27.6)),
    (-568.331, 1.0, None),  # 15
    (-122.249, 3.5, (1.77279, 49.4)),
    (-46.473, 0.5, None),
    (722.991, 9.3, (1.80411, 46.5)),
    (-21, 1.5, (1.86074, 23)),
    (-28.251, 38.1031, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5315441A/embodiment-1")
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
