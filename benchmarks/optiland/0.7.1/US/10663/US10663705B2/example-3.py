"""US10663705B2/example-3: camera lens, 12 elements, 16.66 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.66 / 1.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.316, 1.5, (1.51633, 64.14)),  # 1
    (15.0, 8.82, None),
    (46.333, 4.65, (1.84666, 23.78)),
    (-78.364, 1.24, (1.437, 95)),
    (17.0, 10.34, None),  # 5
    (-17.875, 2.1, (1.59551, 39.24)),
    (25.0, 5.87, (1.618, 63.33)),
    (-46.136, 1.1, None),
    (INF, 1.4, None),  # 9: stop
    (37.313, 6.31, (1.7432, 49.34)),  # 10
    (-37.245, 0.2, None),
    (49.882, 6.77, (1.437, 95)),
    (-33.353, 2.07, None),
    (-295.867, 1.2, (1.85478, 24.8)),
    (21.368, 8.35, None),  # 15
    (33.561, 5.5, (1.79952, 42.22)),
    (-217.693, 2.6, None),
    (119.921, 2.0, (1.883, 40.76)),
    (63.052, 3.18, None),
    (-109.338, 3.0, (1.51633, 64.14)),  # 20
    (-32.214, 3.67, None),
    (31.684, 3.0, (1.883, 40.76)),
    (45.758, 10.26, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.32, 1.54598e-07, -7.63147e-09, 0.0),
    10: (0.0, -7.99511e-06, 9.67542e-09, 0.0),
    11: (0.0, 1.31647e-05, 4.53645e-09, 3.39285e-11),
    21: (0.0, 1.49626e-05, 8.34024e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-3")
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
