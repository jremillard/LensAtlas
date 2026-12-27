"""US8018662B2/example-4: miniature camera lens, 3 elements, 2.755 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.755 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (1.136, 0.435, (1.5247, 56.2)),
    (17.127, 0.4259, None),
    (-1.336, 0.28, (1.6142, 26)),
    (113.986, 0.3072, None),  # 5
    (0.759, 0.592, (1.5247, 56.2)),
    (1.156, 0.5, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.438, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.01354803, -1.351444e-01, 4.561194e-01, -4.9507e+00, 1.380837e+01, -1.997703e+01, 0.0, 0.0),
    3: (0.0, -5.176951e-01, 2.474208e+00, -2.162632e+01, 8.261589e+01, -1.669586e+02, 1.320005e+02, 0.0),
    4: (0.0, -1.889776e+00, 1.03262e+01, -5.118409e+01, 1.742297e+02, -3.063878e+02, 2.151946e+02, 0.0),
    5: (0.0, -2.635824e+00, 1.21652e+01, -3.995768e+01, 8.902605e+01, -1.044775e+02, 5.015896e+01, 0.0),
    6: (-4.85325, -5.426235e-01, 4.459239e-01, -2.630135e-01, 9.668535e-02, -4.078648e-02, 3.120054e-02, -8.779699e-03),
    7: (-2.59426, -4.321099e-01, 2.627892e-01, -6.13259e-02, -7.668307e-02, 6.751941e-02, -2.067252e-02, 1.762155e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8018662B2/example-4")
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
