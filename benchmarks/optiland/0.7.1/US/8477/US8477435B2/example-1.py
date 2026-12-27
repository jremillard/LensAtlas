"""US8477435B2/example-1: miniature camera lens, 4 elements, 4.792 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.792 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.42, 0.87, (1.5247, 56.2)),
    (-7.22, 0.05, None),
    (16.15, 0.316, (1.6142, 26)),
    (1.66, 0.382, None),  # 5
    (-3.06, 0.53, (1.5247, 56.2)),
    (-3.11, 0.08, None),
    (80.0, 1.489, (1.5247, 56.2)),
    (-24.0, 0.4, None),
    (INF, 0.3, (1.51633, 64.12)),  # 10
    (INF, 1.0924, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.7124138, -3.255467e-02, -3.345029e-02, 6.443935e-02, -8.410124e-02, 0.0, 0.0, 0.0),
    3: (76.5037, 6.319932e-03, 3.587828e-01, -3.390403e-01, -3.205488e-02, 0.0, 0.0, 0.0),
    4: (0.0, -7.977956e-02, 2.264327e-01, 1.561367e-01, -7.007116e-01, 0.0, 0.0, 0.0),
    5: (-0.7378725, -5.955688e-02, 3.026794e-01, -1.537807e-01, -8.573522e-02, 0.0, 0.0, 0.0),
    6: (0.0, 7.704037e-03, 9.406414e-02, -3.842276e-02, -2.456153e-02, 1.710539e-02, 4.229176e-02, -8.107767e-02),
    7: (-2.354755, 4.800647e-02, 3.015033e-02, -3.352903e-03, -4.870813e-03, -1.8744e-03, -3.102981e-04, 1.104519e-04),
    8: (0.0, -1.928571e-02, 7.510676e-03, -1.975988e-03, 4.959047e-04, 3.811335e-04, 1.738822e-05, -8.256141e-05),
    9: (-1000.0, -1.514598e-02, -1.263258e-02, 4.078326e-03, -5.722523e-04, -5.72876e-05, 1.467244e-05, 1.25768e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8477435B2/example-1")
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
