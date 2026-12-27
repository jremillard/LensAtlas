"""US8508865B2/table-9: miniature camera lens, 4 elements, 3.269 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.269 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.613, 0.593, (1.544, 56.1)),
    (-5.992, 0.06, None),
    (43.507, 0.346, (1.64, 23.4)),
    (2.352, 0.631, None),  # 5
    (-2.229, 0.548, (1.544, 56.1)),
    (-0.84, 0.268, None),
    (3.907, 0.388, (1.544, 56.1)),
    (0.856, 0.5, None),
    (INF, 0.3, (1.517, 64.17)),  # 10
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.80477, 4.3553e-03, -1.2756e-02, -3.6843e-02, -3.1766e-02, 0.0),
    3: (-108.47, -5.844e-02, -1.2761e-01, 1.6705e-01, -1.0195e-01, 0.0),
    4: (0.0, 4.3374e-02, -3.2744e-01, 5.0289e-01, -1.8573e-01, 0.0),
    5: (4.1238, 1.5815e-02, -1.6029e-01, 1.6373e-01, -4.0825e-02, 0.0),
    6: (-3.2239, 4.2801e-02, -1.2917e-01, 1.1601e-01, -7.9895e-02, 1.5579e-02),
    7: (-3.9619, -1.165e-01, 3.6285e-02, -2.1487e-03, 2.242e-02, -3.8709e-03),
    8: (0.59931, -2.0823e-01, 6.7769e-02, 5.8513e-03, -8.1083e-03, 1.272e-03),
    9: (-6.2852, -1.3091e-01, 5.1653e-02, -1.6715e-02, 3.251e-03, -3.1093e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508865B2/table-9")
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
