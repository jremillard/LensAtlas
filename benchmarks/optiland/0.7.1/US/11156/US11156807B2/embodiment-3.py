"""US11156807B2/embodiment-3: miniature camera lens, 6 elements, 3.5 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.5 / 1.8
HALF_FIELD = 41.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.312, None),  # 1: stop
    (1.681, 0.306, (1.5445, 55.99)),
    (2.025, 0.153, None),
    (1.794, 0.22, (1.6614, 20.41)),
    (1.564, 0.06, None),  # 5
    (2.31, 0.572, (1.5445, 55.99)),
    (139.37, 0.359, None),
    (-93.919, 0.25, (1.6355, 23.97)),
    (5.392, 0.196, None),
    (-18.047, 1.159, (1.5445, 55.99)),  # 10
    (-0.892, 0.219, None),
    (-9.074, 0.459, (1.5352, 56.12)),
    (1.009, 0.555, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.282, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.8704, -2.2447e-02, 3.7862e-03, -1.0288e-02, 7.2315e-04, 0.0, 0.0, 0.0),
    3: (-3.7633, -1.645e-02, 5.4548e-02, -4.9789e-02, 2.469e-02, 0.0, 0.0, 0.0),
    4: (0.3499, -2.0174e-01, 2.6844e-02, 4.795e-03, -4.8767e-03, 0.0, 0.0, 0.0),
    5: (-1.9987, -1.0575e-01, -1.1155e-02, 4.9651e-02, -3.3431e-02, 0.0, 0.0, 0.0),
    6: (2.8556, -4.7122e-02, -9.1025e-03, -8.8474e-02, 1.0781e-01, -8.4354e-02, 0.0, 0.0),
    7: (-90.0, -4.9859e-02, 5.7491e-04, -1.0958e-02, -8.9185e-02, 1.8372e-01, -1.7998e-01, 6.2372e-02),
    8: (-90.0, -3.1532e-01, 2.8595e-01, -6.4519e-01, 7.7341e-01, -4.3263e-01, 9.375e-02, 0.0),
    9: (-89.985, -2.2838e-01, 3.0647e-01, -5.1054e-01, 4.8641e-01, -2.1217e-01, 3.4019e-02, 0.0),
    10: (-90.0, -1.1294e-01, 1.8426e-01, -2.5061e-01, 1.5017e-01, -3.4054e-02, 1.9258e-04, 0.0),
    11: (-3.7918, -1.3858e-01, 1.4713e-01, -1.4973e-01, 1.0507e-01, -4.8208e-02, 1.2751e-02, -1.3892e-03),
    12: (-74.017, -7.5366e-03, -3.6822e-02, 1.9799e-02, -4.1603e-03, 4.1245e-04, -1.6187e-05, 0.0),
    13: (-5.8807, -3.1484e-02, 5.7127e-03, -8.9549e-04, 1.5138e-04, -2.9713e-05, 3.4283e-06, -1.4707e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11156807B2/embodiment-3")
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
