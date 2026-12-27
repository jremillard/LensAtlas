"""USRE47027E/example-4: miniature camera lens, 5 elements, 3.775 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.775 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.023, 0.61, (1.5346, 56.2)),  # 1: stop
    (-5.183, 0.0845, None),
    (4.718, 0.29, (1.6142, 25.6)),
    (1.45, 0.321, None),
    (5.009, 0.519, (1.5346, 56.2)),  # 5
    (-34.447, 0.4905, None),
    (-2.52, 0.5424, (1.5346, 56.2)),
    (-0.94, 0.03, None),
    (95.0, 0.766, (1.5346, 56.2)),
    (1.14, 0.5, None),  # 10
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.421, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.39e-02, 1.22e-02, -2.7e-02, 0.0, 0.0),
    2: (0.0, 7.27e-02, -6.14e-02, 0.0, 0.0, 0.0),
    3: (-43.3, -3.3e-02, 1.068e-01, -1.238e-01, 3.42e-02, 1.16e-02),
    4: (-1.451, -1.69e-01, 2.655e-01, -1.954e-01, 5.57e-02, 3.393e-03),
    5: (-18.0, -4.73e-02, -6.79e-03, 3.63e-02, -5.4e-03, 0.0),
    6: (0.0, -4.97e-02, 2.03e-02, -4.44e-02, 2.46e-02, 1.251e-03),
    7: (2.12, 1.45e-02, 5.82e-02, -3.1e-02, 4.256e-03, 2.075e-03),
    8: (-3.13, -5.45e-02, 3.4e-02, 1.83e-02, -9.964e-03, 1.03e-03),
    9: (0.0, -6.44e-02, 8.226e-03, 2.074e-03, -3.618e-04, 0.0),
    10: (-7.25, -6.09e-02, 1.88e-02, -5.456e-03, 8.217e-04, -5.4e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("USRE47027E/example-4")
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
