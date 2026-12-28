"""US7142372B2/embodiment-1: zoom lens, 4 elements, 10.55 mm, f/6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 10.55 / 6.2

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 0.0025518, 0.00036735, -8.1456e-05, 4.6306e-06),
    3: (0.0, -0.0077626, 0.0022192, -0.0015143, 0.0),
    4: (0.0, 0.044144, -0.0001121, 0.017043, 0.0),
    7: (0.0, 0.012601, -0.0023819, 0.00058418, -5.1456e-05),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.722, 1.0, (1.49176, 57.4)),  # 1
    (5.028, 0.78, None),
    (1.693, 1.7, (1.43875, 95)),  # 3: stop
    (7.39, 8.94, None),
    (26.775, 0.6, (1.76182, 26.5)),  # 5
    (3.917, 1.65, (1.497, 81.6)),
    (-3.44, 0.5, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.4856, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7142372B2/embodiment-1")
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
