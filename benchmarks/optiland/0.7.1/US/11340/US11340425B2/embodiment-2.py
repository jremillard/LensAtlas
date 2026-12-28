"""US11340425B2/embodiment-2: miniature camera lens, 7 elements, 5.167 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.167 / 1.9
HALF_FIELD = 37.195

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.225, None),  # 1: stop
    (4.108, 0.478, (1.5439, 55.95)),
    (14.516, 0.05, None),
    (6.596, 0.322, (1.9515, 29.83)),
    (-41.301, 0.055, None),  # 5
    (-6.644, 0.23, (1.615, 25.92)),
    (3.23, 0.245, None),
    (4.734, 0.995, (1.5439, 55.95)),
    (-2.942, 0.348, None),
    (-2.231, 0.876, (1.5439, 55.95)),  # 10
    (-2.24, 0.533, None),
    (6.907, 0.978, (1.5672, 37.49)),
    (2.984, 0.85, None),
    (-3.074, 0.396, (1.9515, 29.83)),
    (-4.612, 0.001, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.6952e-03, -1.7628e-04, 1.4807e-03, 7.9326e-05, -9.0966e-05, 1.9212e-04, -7.902e-05),
    3: (0.0, -1.6398e-02, 6.2794e-04, 4.4234e-03, -5.5521e-04, -8.2261e-04, 1.7818e-04, -4.5684e-05),
    4: (0.0, -2.9015e-02, -7.7694e-03, -1.3044e-03, 6.4895e-04, 2.1066e-04, -4.7751e-05, 7.1297e-05),
    5: (0.0, -1.1108e-02, -3.5082e-03, 1.5879e-03, 2.1827e-04, -1.0962e-04, -1.5025e-05, -1.5181e-05),
    6: (0.0, 2.8822e-04, 4.2687e-02, -4.9569e-02, 4.5156e-02, -2.636e-02, 8.4443e-03, -1.4645e-03),
    7: (0.0, -3.3397e-02, 5.196e-02, -5.7796e-02, 3.6205e-02, -1.1639e-02, 1.3827e-03, 2.8263e-05),
    8: (0.0, -3.0587e-02, 1.8737e-02, -1.904e-02, 1.1129e-02, -4.9405e-03, 1.3992e-03, -1.6191e-04),
    9: (0.0, -4.0524e-04, -1.1594e-03, -5.096e-03, 4.3065e-03, -2.9231e-03, 9.5338e-04, -1.2153e-04),
    10: (0.0, 1.8754e-02, -5.9732e-03, 8.2605e-03, -6.9708e-03, 2.8466e-03, -5.27e-04, 3.4843e-05),
    11: (0.0, -3.0696e-02, 3.1125e-02, -1.6562e-02, 6.046e-03, -1.4048e-03, 1.8492e-04, -1.0883e-05),
    12: (-252.27, -4.2912e-02, -3.7891e-02, 4.2531e-02, -2.3753e-02, 7.4074e-03, -1.2521e-03, 8.876e-05),
    13: (0.0, -6.3019e-02, 1.276e-02, -1.8905e-03, 1.8017e-04, -2.656e-05, 3.8284e-06, -2.2403e-07),
    14: (0.0, 9.493e-02, -4.6721e-02, 1.3995e-02, -2.3001e-03, 1.8749e-04, -5.035e-06, -9.1865e-08),
    15: (0.0, 8.1389e-02, -3.92e-02, 1.0716e-02, -1.7277e-03, 1.61e-04, -7.9916e-06, 1.6305e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11340425B2/embodiment-2")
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
