"""US8773783B2/example-1: camera lens, 10 elements, 85 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 85 / 1.24

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, -3.80413e-09, 2.51918e-11, -4.18559e-14, 3.29624e-17),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (131.811, 4.83, (1.84666, 23.8)),  # 1
    (449.845, 0.15, None),
    (48.334, 13.3, (1.59522, 67.7)),
    (129.402, 0.15, None),
    (44.37, 15.42, (1.59522, 67.7)),  # 5
    (294.068, 0.88, (1.76499, 15)),
    (1408.144, 2.25, (1.84666, 23.8)),
    (24.597, 14.12, None),
    (INF, 8.99, None),  # 9: stop
    (-27.489, 3.84, (1.76182, 26.5)),  # 10
    (132.719, 10.5, (1.91082, 35.3)),
    (-43.321, 0.15, None),
    (253.916, 3.58, (1.90366, 31.3)),
    (-97.609, 0.99, None),
    (198.461, 1.54, (1.65412, 39.7)),  # 15
    (62.998, 3.52, (1.72916, 54.7)),
    (763.404, 38.35, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8773783B2/example-1")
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
