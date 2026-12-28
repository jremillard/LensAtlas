"""US8773783B2/example-4: camera lens, 9 elements, 51.7 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 51.7 / 1.41

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (0.0, -2.16382e-06, 8.47733e-09, -5.16134e-11, 3.3618e-13),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.261, 4.18, (1.804, 46.6)),  # 1
    (149.853, 0.27, None),
    (33.837, 5.56, (1.59282, 68.6)),
    (68.85, 2.53, None),
    (68.154, 2.04, (1.69895, 30.1)),  # 5
    (22.44, 1.89, None),
    (34.639, 0.69, (1.75728, 16.1)),
    (43.364, 1.29, (1.6668, 33)),
    (28.154, 4.96, None),
    (INF, 9.28, None),  # 10: stop
    (-15.623, 1.46, (1.80518, 25.4)),
    (-166.75, 7.09, (1.83481, 42.7)),
    (-24.619, 0.15, None),
    (-75.475, 2.61, (1.883, 40.8)),
    (-39.557, 0.15, None),  # 15
    (165.083, 4.76, (1.72916, 54.7)),
    (-60.207, 38.94, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8773783B2/example-4")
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
