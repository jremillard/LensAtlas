"""US8953093B2/embodiment-1: camera lens, 8 elements, 51.5 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 51.5 / 1.45

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, -1.02e-06, -1.4e-09, 1.13e-12, -1.33e-15),
    14: (-1.0388, 6.69e-06, -1.24e-09, 2.47e-11, -3.41e-15),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (63.162, 6.056, (1.834805, 42.7)),  # 1
    (-235.242, 0.598, None),
    (-151.479, 1.3, (1.592703, 35.4)),
    (35, 2.0, None),
    (28.841, 7.657, (1.851348, 40.1)),  # 5
    (-198.594, 1.2, (1.61293, 37)),
    (25.666, 14.067, None),
    (INF, 6.004, None),  # 8: stop
    (-22.734, 1.582, (1.64769, 33.8)),
    (26.722, 9.0, (1.883, 40.8)),  # 10
    (-56.939, 0.2, None),
    (222.462, 2.466, (1.71736, 29.5)),
    (34.696, 6.815, (1.801387, 45.4)),
    (-50.857, 35.998, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8953093B2/embodiment-1")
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
