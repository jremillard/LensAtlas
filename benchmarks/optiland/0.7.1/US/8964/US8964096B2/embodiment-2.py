"""US8964096B2/embodiment-2: camera lens, 8 elements, 51.5 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.5 / 1.44

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (0.0, -1.01e-06, -9.23e-10, -4.3e-12, 1.53e-14),
    12: (0.0, 2.53e-06, -9.11e-10, 1.21e-11, -3.07e-14),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.429, 5.744, (1.834807, 42.7)),  # 1
    (582.707, 0.1, None),
    (24.497, 4.861, (1.904599, 35.4)),
    (42.17, 1.5, None),
    (78.28, 1.6, (1.761818, 37.2)),  # 5
    (17.331, 9.946, None),
    (INF, 7.607, None),  # 7: stop
    (-21.793, 1.8, (1.84666, 23.7)),
    (125.879, 5.803, (1.83481, 42.7)),
    (-35.453, 0.2, None),  # 10
    (757.383, 4.5, (1.910822, 35.2)),
    (-87.538, 0.5, None),
    (-205.395, 5.445, (1.910822, 35.2)),
    (-30.329, 1.0, (1.761818, 26.6)),
    (-41.912, 37.7, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8964096B2/embodiment-2")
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
