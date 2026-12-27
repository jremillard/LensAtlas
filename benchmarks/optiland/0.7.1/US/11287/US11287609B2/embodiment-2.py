"""US11287609B2/embodiment-2: miniature camera lens, 7 elements, 4.728 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.728 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.255, None),  # 1: stop
    (3.051, 0.377, (2.1584, 50.73)),
    (4.045, 0.025, None),
    (2.535, 0.313, (1.5468, 55.81)),
    (3.061, 0.498, None),  # 5
    (11.274, 0.344, (1.71, 30.24)),
    (4.992, 0.043, None),
    (25.911, 1.339, (1.5468, 55.81)),
    (5.514, 0.018, None),
    (3.495, 0.39, (1.6407, 23.82)),  # 10
    (2.168, 0.018, None),
    (2.05, 0.516, (1.5462, 55.82)),
    (7.586, 0.018, None),
    (1.431, 0.938, (1.5363, 55.69)),
    (1.758, 0.537, None),  # 15
    (INF, 0.21, (1.5183, 64.17)),
    (INF, 0.988, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.63165, -6.58e-03, -2.08e-03, -5.8e-05, 8.54e-04, -8.2e-04, 1.61e-04, -3.7e-06),
    3: (-8.7268, -3.086e-02, 3.2297e-02, -1.896e-02, 5.548e-03, -1.31e-03, 3.42e-04, -4.5e-05),
    4: (1.9252, -8.712e-02, 5.8763e-02, -3.389e-02, 1.0035e-02, -4.42e-03, 1.427e-03, -3e-05),
    5: (4.2744, -1.311e-02, -3.871e-02, 6.3345e-02, -9.646e-02, 7.2306e-02, -2.981e-02, 5.124e-03),
    6: (-112.49, -8.867e-02, 6.5529e-02, -1.5385e-01, 1.7492e-01, -1.1126e-01, 3.7195e-02, -4.48e-03),
    7: (-47.062, -6.255e-02, 1.0516e-01, -1.884e-01, 1.7756e-01, -9.564e-02, 3.0262e-02, -4.24e-03),
    8: (273.93, -3.534e-02, 9.4405e-02, -1.1091e-01, 6.5194e-02, -1.806e-02, 2.185e-03, -9.8e-05),
    9: (-1232.8, -1.1924e-01, 4.5889e-02, -2.924e-02, 1.0717e-02, 6.42e-04, -1.48e-03, 2.82e-04),
    10: (-280.22, -2.216e-02, -2.385e-02, 3.9223e-02, -4.023e-02, 1.8156e-02, -3.75e-03, 3.02e-04),
    11: (-17.716, -1.0312e-01, 5.2545e-02, 1.4551e-02, -3.153e-02, 1.3859e-02, -2.57e-03, 1.78e-04),
    12: (-6.0725, 2.4421e-02, -1.0216e-01, 8.811e-02, -4.008e-02, 9.436e-03, -1.11e-03, 5.33e-05),
    13: (-172.66, 7.8878e-02, -1.2327e-01, 7.4083e-02, -2.453e-02, 4.555e-03, -4.4e-04, 1.7e-05),
    14: (-4.0804, -1.6099e-01, 4.7083e-02, -4.81e-03, -1.7e-04, 8.28e-05, -6.8e-06, 1.85e-07),
    15: (-2.0213, -1.022e-01, 3.582e-02, -8.06e-03, 1.126e-03, -9.3e-05, 4.2e-06, -7.9e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287609B2/embodiment-2")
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
