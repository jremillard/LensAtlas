"""US8427759B2/example-1: miniature camera lens, 3 elements, 2.778 mm, f/2.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.778 / 2.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0101, None),  # 1: stop
    (0.991, 0.4377, (1.5247, 56.2)),
    (11.252, 0.2, None),
    (-1.888, 0.2995, (1.6142, 26)),
    (12.583, 0.43, None),  # 5
    (1.256, 0.6616, (1.5247, 56.2)),
    (2.003, 0.35, None),
    (INF, 0.3, (1.51633, 64.2)),
    (INF, 0.5936, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 7.32863e-02, -2.929952e-01, 9.756204e-01, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.402649e-01, 8.559119e-01, -1.002302e+00, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -6.915185e-01, 5.621113e+00, -1.574395e+01, 1.659025e+01, -1.707965e+00, 0.0, 0.0),
    5: (0.0, -6.135715e-01, 4.249213e+00, -9.38055e+00, 1.078944e+01, -3.227468e+00, 0.0, 0.0),
    6: (-9.002869, -7.304172e-02, -3.563316e-01, 1.145037e+00, -1.886568e+00, 1.74835e+00, -8.718579e-01, 1.812686e-01),
    7: (-1.563085, -2.460672e-01, 9.489244e-02, -1.609943e-02, -3.619836e-02, 2.63837e-02, -5.759371e-03, -3.783857e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427759B2/example-1")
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
