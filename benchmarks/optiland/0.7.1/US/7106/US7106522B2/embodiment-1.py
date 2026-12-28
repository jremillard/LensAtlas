"""US7106522B2/embodiment-1: camera lens, 5 elements, 11.34 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 11.34 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, -0.000149652, 1.1782e-05, -2.6574e-07, 2.27204e-09),
    2: (-0.029739, -0.000633576, -2.0221e-06, 3.49313e-07, -3.82755e-08),
    6: (-1.173577, 0.00102349, -7.375e-05, 8.32566e-06, -2.11766e-06),
    7: (0.177981, 0.000211388, -1.19775e-05, -2.92611e-05, 1.24517e-06),
    9: (0.129121, 0.00200441, -0.000233347, 0.000182909, -2.02375e-05),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (184.865, 1.32, (1.8061, 40.74)),  # 1
    (5.385, 1.59, None),
    (8.83, 1.86, (1.8467, 23.78)),
    (25.847, 6.043, None),
    (INF, 0.22, None),  # 5: stop
    (4.326, 2.09, (1.6935, 53.2)),
    (-16.927, 0.22, None),
    (16.431, 0.94, (1.8211, 24.06)),
    (3.779, 11.563, None),
    (51.571, 1.59, (1.7725, 49.62)),  # 10
    (-19.128, 1.872, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7106522B2/embodiment-1")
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
