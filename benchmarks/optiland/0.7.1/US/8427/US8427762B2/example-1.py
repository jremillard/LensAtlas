"""US8427762B2/example-1: camera lens, 9 elements, 85 mm, f/1.24. Optiland 0.7.1.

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
    5: (0.0, -1.12513e-07, -9.79428e-11, 5.86614e-14, -9.26299e-17),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.365, 3.5, (1.84666, 23.9)),  # 1
    (151.535, 0.15, None),
    (69.419, 11.83, (1.56907, 71.3)),
    (351.642, 0.15, None),
    (46.412, 18.0, (1.56907, 71.3)),  # 5
    (194.777, 0.5, None),
    (260.486, 6.15, (1.78472, 25.7)),
    (27.078, 10.38, None),
    (INF, 8.55, None),  # 9: stop
    (-31.709, 2.7, (1.72047, 34.7)),  # 10
    (68.553, 10.47, (1.83481, 42.7)),
    (-47.485, 0.15, None),
    (257.579, 4.9, (1.883, 40.8)),
    (-100.054, 1.0, None),
    (571.442, 1.8, (1.65412, 39.7)),  # 15
    (50.418, 6.7, (1.804, 46.6)),
    (2016.573, 39.13, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8427762B2/example-1")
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
