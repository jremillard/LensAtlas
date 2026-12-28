"""US8116013B2/embodiment-2: fisheye lens, 5 elements, 1.803 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.803 / 2.4

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (-1050.0, 0.000114, 1.35e-07, 0.0, 0.0),
    2: (-1.51, 0.0026, 0.000548, 6.5e-06, -9.26e-08),
    3: (0.0, -0.0196, -0.000519, 0.0, 0.0),
    4: (-1.36, 0.00308, -0.000821, -0.000616, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.231, 1.0, (1.49154, 57.8)),  # 1
    (3.203, 3.752, None),
    (-161.902, 1.0, (1.53046, 55.8)),
    (1.866, 0.765, None),
    (7.24, 1.805, (1.834, 37.2)),  # 5
    (-3.899, 0.365, None),
    (INF, 0.5, None),  # 7: stop
    (8.247, 1.0, (1.92286, 18.9)),
    (1.917, 2.307, (1.8061, 40.9)),
    (-4.713, 1.285, None),  # 10
    (INF, 1.0, (1.53046, 55.8)),
    (INF, 0.975, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8116013B2/embodiment-2")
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
