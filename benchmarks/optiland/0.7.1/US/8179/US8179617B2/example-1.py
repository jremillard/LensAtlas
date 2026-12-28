"""US8179617B2/example-1: wide-angle lens, 16 elements, 17.3 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 17.3 / 4.08

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (-0.604712, 2.34342e-07, -5.84547e-08, 2.31497e-10, -8.25084e-13),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.032, 3.5, (1.78472, 25.7)),  # 1
    (27.725, 6.93, None),
    (31.865, 3.5, (1.58313, 59.4)),
    (13.517, 13.14, None),
    (91.868, 2.2, (1.497, 81.5)),  # 5
    (15.964, 7.78, None),
    (107.797, 7.29, (1.65412, 39.7)),
    (-19.345, 1.4, (1.83481, 42.7)),
    (35.295, 1.5, None),
    (44.257, 6.95, (1.65412, 39.7)),  # 10
    (-13.418, 1.0, (1.7725, 49.6)),
    (-62.398, 0.6, None),
    (48.27, 8.0, (1.7495, 35.3)),
    (-73.913, 5.98, None),
    (INF, 0.5, None),  # 15: stop
    (33.082, 2.88, (1.5927, 35.3)),
    (-68.298, 0.7, None),
    (-159.71, 1.0, (1.834, 37.2)),
    (13.505, 4.58, (1.56732, 42.8)),
    (-20.235, 1.15, None),  # 20
    (-15.707, 1.0, (1.834, 37.2)),
    (92.413, 0.15, None),
    (37.208, 4.78, (1.497, 81.5)),
    (-17.223, 0.15, None),
    (323.333, 1.2, (1.834, 37.2)),  # 25
    (20.255, 7.45, (1.497, 81.5)),
    (-32.065, 0.15, None),
    (-1491.679, 1.75, (1.80518, 25.4)),
    (-136.318, 52.69, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8179617B2/example-1")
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
