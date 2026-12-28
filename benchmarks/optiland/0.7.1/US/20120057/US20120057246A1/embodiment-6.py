"""US20120057246A1/embodiment-6: zoom lens, 9 elements, 20.59 mm, f/3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 20.59 / 3.54

ASPHERES = {  # surface: conic constant, A4, A6, A8
    16: (1.736655, 7.058302e-05, 2.07556e-07, 1.363424e-09),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.963, 1.2, (1.7433, 49.2)),  # 1
    (14.414, 5.92, None),
    (-113.829, 1.2, (1.65844, 50.9)),
    (44.93, 0.22, None),
    (25.485, 2.36, (1.92286, 20.9)),  # 5
    (52.044, 20.389, None),
    (31.391, 2.39, (1.48749, 70.4)),
    (-29.962, 0.4, None),
    (16.36, 3.36, (1.70154, 41.1)),
    (-43.72, 0.67, (1.84666, 23.8)),  # 10
    (27.117, 2.1, None),
    (INF, 2.892, None),  # 12: stop
    (-34.062, 0.9, (1.497, 81.6)),
    (34.062, 6.157, None),
    (40.498, 3.5, (1.58913, 61.1)),  # 15
    (-20.646, 1.75, None),
    (-21.829, 1.6, (1.60342, 38)),
    (-50.887, 21.677, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 1.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20120057246A1/embodiment-6")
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
