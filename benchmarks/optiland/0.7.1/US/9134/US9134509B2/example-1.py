"""US9134509B2/example-1: miniature camera lens, 4 elements, 3.73 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.73 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.686, 0.301, (1.5351, 56.1)),  # 1
    (-2.329, 0.179, None),
    (1.511, 0.717, (1.5351, 56.1)),  # 3: stop
    (24.149, 0.742, None),
    (-0.589, 0.283, (1.6142, 26)),  # 5
    (-0.875, 0.05, None),
    (2.881, 0.848, (1.5351, 56.1)),
    (-16.035, 0.2, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 2.064, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.824, -1.247e-02, 1.49e-03, 2.796e-03, -4.135e-04, 0.0, 0.0, 0.0),
    2: (0.0, 5.469e-02, -1.445e-02, 7.287e-03, -3.925e-04, 0.0, 0.0, 0.0),
    3: (-3.275, 4.305e-02, 6.732e-03, -4.926e-03, -3.314e-02, 0.0, 0.0, 0.0),
    4: (0.0, -6.739e-02, -7.396e-02, 7.107e-02, -6.476e-02, 0.0, 0.0, 0.0),
    5: (-2.377, -5.025e-01, 6.576e-01, 6.524e-01, -1.587e+00, 4.704e-01, 6.153e-01, -3.462e-01),
    6: (-0.7686, 6.618e-02, 2.93e-01, 1.672e-01, -3.392e-01, 1.112e-01, 3.17e-02, -1.767e-02),
    7: (-75.04, 1.343e-02, 6.944e-03, -6.147e-03, 1.824e-03, 7.246e-05, -1.192e-04, 1.466e-05),
    8: (0.0, -3.417e-02, 2.525e-02, -8.31e-03, 7.811e-04, 2.376e-04, -4.056e-05, -4.818e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9134509B2/example-1")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
