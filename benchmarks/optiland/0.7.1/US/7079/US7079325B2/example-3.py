"""US7079325B2/example-3: camera lens, 7 elements, 1 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.258, 0.205, (1.7725, 49.77)),  # 1
    (2.251, 0.346, None),
    (INF, 1.33, (1.84666, 23.82)),
    (INF, 0.216, None),
    (-1.601, 0.377, (1.85, 40.04)),  # 5
    (225.358, 0.087, None),
    (11.123, 0.296, (1.62004, 39.29)),
    (-1.694, 2.818, None),
    (INF, 0.282, None),  # 9: stop
    (1.211, 0.797, (1.717, 47.86)),  # 10
    (-5.506, 0.02, None),
    (-19.16, 0.164, (1.84666, 23.82)),
    (1.723, 0.461, None),
    (-1.526, 0.164, (1.84666, 23.82)),
    (-2.471, 0.02, None),  # 15
    (4.471, 0.327, (1.522, 52.2)),
    (-1.859, 1.455, None),
    (INF, 0.307, (1.5168, 64.2)),
    (INF, 0.102, None),
    (INF, 0.123, (1.5168, 64.2)),  # 20
    (INF, 0.102, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.983e-01, -4.046e-01, 2.663e-01, -6.991e-02),
    2: (0.0, 4.586e-01, -1.878e-01, -1.218e-01, 3.315e-01),
    12: (0.0, 9.413e-02, -2.306e-01, 1.616e-01, -7.092e-02),
    13: (0.0, 2.761e-01, -5.356e-03, -4.808e-03, 5.954e-01),
    16: (0.0, -1.678e-02, 2.537e-02, -1.248e-01, 5.898e-02),
    17: (0.0, 9.025e-03, 1.056e-02, -7.479e-02, 1.432e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7079325B2/example-3")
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
