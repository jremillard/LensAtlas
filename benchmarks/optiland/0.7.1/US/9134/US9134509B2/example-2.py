"""US9134509B2/example-2: miniature camera lens, 4 elements, 3.87 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.87 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.769, 0.314, (1.5351, 56.1)),  # 1
    (-2.311, 0.065, None),
    (1.559, 0.692, (1.5351, 56.1)),  # 3: stop
    (18.405, 0.733, None),
    (-0.595, 0.283, (1.6142, 26)),  # 5
    (-0.889, 0.05, None),
    (2.832, 0.82, (1.5351, 56.1)),
    (-22.91, 0.2, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 2.179, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.102, -1.396e-02, 1.004e-03, 2.828e-03, -3.52e-04, 0.0, 0.0, 0.0),
    2: (0.0, 5.59e-02, -1.477e-02, 7.12e-03, -2.292e-04, 0.0, 0.0, 0.0),
    3: (-3.306, 4.392e-02, 8.458e-03, -3.497e-03, -3.472e-02, 0.0, 0.0, 0.0),
    4: (0.0, -6.996e-02, -7.308e-02, 7.469e-02, -6.488e-02, 0.0, 0.0, 0.0),
    5: (-2.444, -5.005e-01, 6.61e-01, 6.555e-01, -1.611e+00, 4.936e-01, 6.199e-01, -3.533e-01),
    6: (-0.768, 6.611e-02, 2.925e-01, 1.666e-01, -3.39e-01, 1.11e-01, 3.197e-02, -1.779e-02),
    7: (-71.94, 1.354e-02, 6.745e-03, -6.162e-03, 1.824e-03, 7.195e-05, -1.196e-04, 1.448e-05),
    8: (0.0, -3.515e-02, 2.49e-02, -8.332e-03, 7.898e-04, 2.375e-04, -4.146e-05, -6.818e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9134509B2/example-2")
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
