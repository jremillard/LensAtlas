"""US9323027B2/embodiment-4: miniature camera lens, 5 elements, 1.529 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.529 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.0899, 0.6, (1.713, 53.94)),  # 1
    (2.4305, 2.1685, None),
    (-4.5965, 2.2057, (1.636, 23.89)),
    (-2.9415, 0.3934, None),
    (INF, 0.2347, None),  # 5: stop
    (-2.9046, 1.9551, (1.532, 55.86)),
    (-2.5795, 0.1, None),
    (2.5648, 1.7976, (1.532, 55.86)),
    (-1.685, 0.0953, None),
    (-1.5036, 0.3548, (1.636, 23.89)),  # 10
    (-7.1204, 1.0, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 0.7121, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.8e-03, 2e-04, -1e-04, 0.0),
    4: (0.0, 2.43e-02, -3.9e-03, 7e-04, 0.0),
    6: (9.5223, 4.99e-02, 1.07e-01, -2.902e-01, 3.552e-01),
    7: (0.4865, -5.2e-03, -8e-03, 2.4e-03, -5e-04),
    8: (-1.2582, -9e-04, 7e-04, -8e-04, -7e-04),
    9: (-0.1697, 1.26e-02, 2.7e-03, 1.2e-03, 3e-04),
    10: (-0.3253, 1.13e-02, 9.7e-03, 2.2e-03, 6e-04),
    11: (0.0, 1.87e-02, 3.1e-03, 1.2e-03, -2e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323027B2/embodiment-4")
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
