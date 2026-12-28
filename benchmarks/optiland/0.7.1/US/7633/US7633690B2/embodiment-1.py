"""US7633690B2/embodiment-1: miniature camera lens, 4 elements, 3.64 mm, f/2.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.64 / 2.94

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (-0.814857, 0.0933546, 0.156291, -0.270276, 0.491412),
    2: (-1.020496, 0.0360552, 0.0, 0.0, 0.0),
    3: (5.618813, 0.0374498, -0.245422, 0.880929, -0.346733),
    4: (0.0, 0.0482883, -0.0366867, -0.00103528, 0.374112),
    5: (0.0, -0.0799988, 0.162944, -0.231694, 0.105829),
    6: (-4.000614, -0.254496, 0.451907, -0.232175, 0.0344666),
    7: (-1.766567, 0.244689, -0.0879476, 0.0172483, -0.00180884),
    8: (0.0, 0.135029, -0.0618082, 0.0135973, -0.00103097),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.1736, 0.45, (1.68976, 52.7)),  # 1: stop
    (2.7574, 0.372, None),
    (-1.8155, 0.4, (1.632, 23.4)),
    (-4.2562, 0.359, None),
    (-4.7608, 0.573, (1.53318, 57)),  # 5
    (-0.9945, 0.426, None),
    (-0.7556, 0.61, (1.53318, 57)),
    (-2.1256, 0.4, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.31, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7633690B2/embodiment-1")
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
