"""US20140071331A1/embodiment-4: camera lens, 8 elements, 51.5 mm, f/1.45. Optiland 0.7.1.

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
    5: (0.0, -1.05e-06, -6.57e-10, -1.73e-12, 4.21e-15),
    14: (-1.6554, 5.1e-06, -9.77e-10, 2.06e-11, -8.11e-15),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.388, 6.04, (1.834805, 42.7)),  # 1
    (-214.645, 0.37, None),
    (-156.603, 1.3, (1.592703, 35.5)),
    (35, 3.0, None),
    (28.547, 7.17, (1.851348, 40.1)),  # 5
    (-503.384, 1.2, (1.61293, 37)),
    (25.007, 14.509, None),
    (INF, 6.333, None),  # 8: stop
    (-21.841, 2.8, (1.64769, 33.8)),
    (30.673, 7.94, (1.883, 40.8)),  # 10
    (-47.908, 0.2, None),
    (247.339, 2.13, (1.69895, 30.1)),
    (38.671, 7.0, (1.768015, 49.2)),
    (-50.305, 36.098, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20140071331A1/embodiment-4")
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
