"""US9261673B2/example-5: miniature camera lens, 7 elements, 8.67 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.67 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.768, 1.225, (1.5346, 56.1)),  # 1
    (13.787, 0.006, None),
    (INF, 0.121, None),  # 3: stop
    (9.112, 1.131, (1.6355, 24)),
    (5.264, 0.174, None),  # 5
    (6.739, 0.562, (1.5346, 56.1)),
    (-18.422, 0.894, None),
    (-4.36, 1.12, (1.5346, 56.1)),
    (-4.203, 0.023, None),
    (-13.261, 1.306, (1.6355, 24)),  # 10
    (-11.418, 0.915, None),
    (9.779, 1.044, (1.6355, 24)),
    (5.107, 0.545, None),
    (6.05, 1.172, (1.5346, 56.1)),
    (3.667, 0.68, None),  # 15
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.392, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.442e-04, -4.252e-04, -5.829e-05, 7.729e-06, -7.729e-07, -2.721e-07, 2.173e-08),
    2: (0.0, 1.225e-02, -1.77e-02, 5.696e-03, -8.952e-04, 4.534e-05, 5.387e-06, -6.549e-07),
    4: (0.0, 1.248e-02, -2.005e-02, 7.57e-03, -1.47e-03, 1.137e-04, 1.042e-05, -1.989e-06),
    5: (0.0, 4.826e-03, -1.017e-02, 2.627e-03, -3.251e-04, 9.698e-06, 1.282e-06, -3.44e-08),
    6: (0.0, 3.529e-03, -7.102e-03, 1.423e-03, -1.676e-04, 1.021e-05, 5.379e-07, -5.165e-09),
    7: (0.0, -3.71e-03, -2.157e-04, 2.36e-04, -5.668e-06, 1.774e-07, 1.109e-07, 3.634e-08),
    8: (0.0, -3.15e-03, 1.43e-03, 1.997e-04, -3.485e-05, -3.109e-07, 2.738e-07, 1.097e-08),
    9: (0.0, -3.571e-03, 2.703e-04, -1.163e-05, 1.381e-06, -1.482e-06, -2.457e-08, 1.603e-08),
    10: (0.0, -7.473e-03, -8.908e-04, -1.243e-04, 5.264e-06, -5.447e-07, -1.393e-07, 2.669e-08),
    11: (0.0, -3.477e-03, -4.574e-04, 1.27e-05, 7.131e-08, 1.551e-07, 2.009e-08, -1.129e-09),
    12: (0.0, -7.052e-03, 3.262e-05, 4.109e-06, 3.024e-07, 2.279e-09, -2.325e-10, -1.801e-11),
    13: (0.0, -7.766e-03, 1.105e-04, -3.842e-07, -9.066e-08, 5.815e-09, -4.823e-11, -5.462e-12),
    14: (0.0, -1.216e-02, 3.947e-04, -1.379e-06, 3.881e-08, -3.941e-09, -4.418e-10, 1.538e-11),
    15: (-3.754, -6.588e-03, 3.515e-04, -1.117e-05, 1.138e-07, 1.115e-08, -5.171e-10, 6.563e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261673B2/example-5")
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
