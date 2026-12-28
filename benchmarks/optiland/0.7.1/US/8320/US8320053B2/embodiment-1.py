"""US8320053B2/embodiment-1: zoom lens, 12 elements, 127.61 mm, f/3.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 127.61 / 3.95

ASPHERES = {  # surface: conic constant, A4, A6
    16: (0.0, 7.47648e-05, -1.64583e-06),
    17: (0.0, 0.000270888, -1.85763e-06),
    22: (-0.49373, -0.000176554, -2.1963e-06),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (66.86817, 1.2, (1.84666, 23.8)),  # 1
    (38.16098, 6.602, (1.497, 81.6)),
    (-1373.59827, 0.15, None),
    (38.33234, 3.495, (1.62041, 60.3)),
    (108.37417, 0.15, None),  # 5
    (26.32758, 4.009, (1.497, 81.6)),
    (73.36717, 25.1, None),
    (42.57972, 0.8, (1.883, 40.8)),
    (8.14724, 2.61, None),
    (-26.06181, 0.501, (1.8042, 46.5)),  # 10
    (7.77862, 1.535, None),
    (10.12112, 2.87, (1.84666, 23.8)),
    (-35.09253, 0.501, (1.883, 40.8)),
    (22.58731, 1.7, None),
    (INF, 1.0, None),  # 15: stop
    (8.64379, 2.591, (1.58913, 61.3)),
    (100, 0.15, None),
    (11.20512, 0.8, (1.6727, 32.2)),
    (6.92804, 14.78, None),
    (29.3099, 0.8, (1.84666, 23.8)),  # 20
    (10.20742, 0.15, None),
    (7.6082, 3.567, (1.58913, 61.3)),
    (-13.01704, 1.11, None),
    (INF, 2.01, (1.5168, 64.2)),
    (INF, 3.54, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8320053B2/embodiment-1")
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
