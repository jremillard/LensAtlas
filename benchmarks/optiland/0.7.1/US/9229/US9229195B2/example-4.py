"""US9229195B2/example-4: miniature camera lens, 5 elements, 2.87 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.87 / 2.46
HALF_FIELD = 44.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.02, None),  # 1: stop
    (9.5, 0.767, (1.544, 55.57)),
    (-1.268, 0.055, None),
    (4.464, 0.27, (1.635, 23.91)),
    (1.543, 0.538, None),  # 5
    (-1.417, 0.607, (1.544, 55.57)),
    (-0.953, 0.032, None),
    (2.073, 0.271, (1.535, 56.16)),
    (2.243, 0.169, None),
    (3.638, 0.41, (1.535, 56.16)),  # 10
    (1.291, 0.337, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.635, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.109e-02, -5.878e-01, 1.517e+00, -1.817e+00, 0.0, 0.0, 0.0),
    3: (-10.22, -4.793e-01, 7.284e-01, -1.384e+00, 1.902e+00, -1.174e+00, 0.0, 0.0),
    4: (0.0, -1.186e-01, -7.674e-02, 3.369e-01, -1.941e-01, 0.0, 0.0, 0.0),
    5: (-6.2, -3.728e-02, 6.93e-02, -9.313e-02, 1.192e-01, -6.097e-02, 0.0, 0.0),
    6: (0.1846, 1.606e-01, -1.076e-01, 4.239e-01, -1.92e-01, -2.061e-01, 2.243e-01, -6.194e-02),
    7: (-5.462, -5.923e-01, 9.89e-01, -1.271e+00, 1.186e+00, -5.6e-01, 1.008e-01, 0.0),
    8: (-1.182, -2.542e-01, 1.208e-01, -2.459e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.446e-01, 4.357e-02, -7.494e-03, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -6.492e-02, 3.083e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-3.416, -1.311e-01, 7.851e-02, -4.457e-02, 1.779e-02, -4.425e-03, 5.945e-04, -3.267e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9229195B2/example-4")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
