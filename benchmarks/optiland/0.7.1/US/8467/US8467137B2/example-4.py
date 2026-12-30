"""US8467137B2/example-4: miniature camera lens, 5 elements, 3.812 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.812 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.713, 0.605, (1.535, 56.2)),
    (-5.188, 0.025, None),
    (11.629, 0.29, (1.614, 25.6)),
    (1.868, 0.35, None),  # 5
    (8.068, 0.45, (1.535, 56.2)),
    (7.62, 0.35, None),
    (-7.166, 0.7, (1.535, 56.2)),
    (-0.902, 0.17, None),
    (-6.939, 0.47, (1.535, 56.2)),  # 10
    (1.049, 0.43, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.553, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.112, 3.636e-02, -1.523e-02, -4.869e-02, 0.0, 0.0, 0.0),
    3: (0.0, 6.175e-02, -1.849e-01, 5.116e-02, 0.0, 0.0, 0.0),
    4: (0.0, -7.981e-03, 7.358e-02, -2.527e-01, 1.908e-01, 0.0, 0.0),
    5: (-0.5326, -9.71e-02, 3.39e-01, -4.272e-01, 2.613e-01, -5.235e-02, 0.0),
    6: (-0.8897, -1.475e-01, 5.695e-02, 1.107e-01, -8.72e-02, 8.678e-03, 0.0),
    7: (0.0, -1.327e-01, 7.183e-03, 2.671e-02, -1.9e-03, -2.762e-03, 0.0),
    8: (0.0, -3.088e-02, -1.489e-02, -7.802e-02, 7.15e-02, -2.059e-02, 0.0),
    9: (-4.031, -1.308e-01, 1.423e-01, -1.448e-01, 7.419e-02, -1.303e-02, 0.0),
    10: (0.0, -1.129e-01, 3.835e-02, -3.609e-03, 0.0, 0.0, 0.0),
    11: (-7.506, -1.076e-01, 5.139e-02, -1.854e-02, 3.991e-03, -4.714e-04, 2.306e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8467137B2/example-4")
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
