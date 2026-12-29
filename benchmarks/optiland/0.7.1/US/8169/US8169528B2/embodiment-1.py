"""US8169528B2/embodiment-1: miniature camera lens, 4 elements, 3.46 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # the stop is -0.126 in front of it, no result depends on that
EPD = 3.46 / 2.85

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    1: (-0.971028, 0.0486071, -0.173593, 0.860036, -1.45623, 0.0),
    2: (0.0, 0.0241646, -0.856292, 3.46173, -5.05661, 0.0),
    3: (-1.0, 0.0346175, -0.787365, 3.3994, -4.73715, 0.0),
    4: (1.5955, 0.109564, -0.334719, 1.06515, -1.10036, 0.415705),
    5: (-93.4645, -0.0645697, 0.0443674, -0.320964, 0.265779, -0.156191),
    6: (5.11337, -0.186963, 0.299801, -0.225813, 0.0750206, 0.0),
    7: (-11.384, -0.361962, 0.191258, -0.0377715, 0.00199641, 0.0),
    8: (-5.26154, -0.179725, 0.0803241, -0.0294048, 0.0059234, -0.000544852),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.32494, 0.55, (1.544, 55.9)),  # 1: stop
    (-11.0112, 0.069, None),
    (-17.7885, 0.491, (1.632, 23.4)),
    (2.78543, 0.478, None),
    (-2.89966, 0.522, (1.544, 55.9)),  # 5
    (-3.1441, 0.05, None),
    (1.45255, 0.657, (1.53, 55.8)),
    (1.18979, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.495, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8169528B2/embodiment-1")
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
