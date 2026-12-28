"""US8134787B2/embodiment-1: fisheye lens, 5 elements, 0.834 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.834 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8
    3: (-233.398, -0.00076, -0.00013, 9.51e-06),
    4: (-0.71717, -0.00582, 0.018467, -0.00279),
    5: (-0.41233, 0.008581, 0.015174, -0.00375),
    6: (0.0, 0.019723, -0.00546, 0.0),
    8: (-1.92713, -0.01156, 0.024463, 0.0),
    9: (-1.10009, -0.1707, 0.1312, -0.02413),
    10: (-5.37519, -0.04309, 0.034263, 0.019061),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.374, 0.8, (1.5168, 64.2)),  # 1
    (2.563, 2.426, None),
    (-17.403, 0.8, (1.52996, 55.8)),
    (1.203, 1.285, None),
    (4.429, 1.5, (1.58547, 29.9)),  # 5
    (-3.935, 0.555, None),
    (INF, 0.1, None),  # 7: stop
    (1.841, 0.7, (1.58547, 29.9)),
    (0.451, 1.902, (1.52996, 55.8)),
    (-1.661, 0.7, None),  # 10
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.566, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8134787B2/embodiment-1")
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
