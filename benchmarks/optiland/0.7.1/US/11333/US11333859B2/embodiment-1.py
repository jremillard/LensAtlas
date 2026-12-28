"""US11333859B2/embodiment-1: miniature camera lens, 6 elements, 3.516 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.516 / 1.87
HALF_FIELD = 39.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.277, None),  # 1: stop
    (1.652, 0.49, (1.5457, 55.95)),
    (1.626, 0.068, None),
    (1.555, 0.231, (1.6672, 20.41)),
    (1.463, 0.137, None),  # 5
    (3.605, 0.4, (1.5457, 55.95)),
    (3.456, 0.03, None),
    (2.909, 0.363, (1.5456, 56.03)),
    (-60.648, 0.453, None),
    (3.012, 0.527, (1.5457, 55.95)),  # 10
    (-12.558, 0.678, None),
    (6.86, 0.465, (1.5456, 56.03)),
    (1.656, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.3, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.65853, -3.1747e-02, 4.2516e-02, -1.5384e-01, 2.9366e-01, -3.2139e-01, 1.7453e-01, -2.9363e-02),
    3: (-15.137, -8.7675e-02, 2.2165e-01, -3.1881e-01, 3.9247e-01, -2.246e-01, -2.2736e-02, 1.0629e-01),
    4: (-4.2791, -4.2586e-01, 5.3456e-01, -2.7784e-01, -5.6494e-03, 6.6752e-02, -1.3964e-01, 1.1478e-01),
    5: (-1.0065, -2.0483e-01, 3.1589e-01, -4.6042e-01, 1.2931e+00, -2.3864e+00, 2.1029e+00, -7.0838e-01),
    6: (10.23, -3.1047e-02, -3.3706e-02, 1.3003e-01, -8.3569e-01, 1.596e+00, -1.3295e+00, 4.8191e-01),
    7: (-63.157, -3.503e-01, -1.2366e-01, 1.477e+00, -2.7524e+00, 2.4422e+00, -1.1099e+00, 2.7447e-01),
    8: (2.7651, -6.6364e-01, 4.2333e-01, 1.3314e-01, 4.5526e-01, -1.7906e+00, 1.7088e+00, -5.2038e-01),
    9: (2738.2, -2.6429e-01, 5.7183e-02, 3.0351e-01, -4.1175e-01, 2.0866e-01, -4.7884e-02, 4.7227e-03),
    10: (-46.64, -1.2205e-02, -1.5107e-01, -6.1206e-02, 3.447e-01, -3.2952e-01, 1.3805e-01, -2.1869e-02),
    11: (-65.114, -7.4724e-02, -1.4375e-02, -8.8447e-02, 1.4996e-01, -7.815e-02, 1.7134e-02, -1.2111e-03),
    12: (-2191.9, -3.0073e-01, 1.3066e-01, 2.0546e-03, -1.5133e-02, 4.2487e-03, -4.4512e-04, 1.2433e-05),
    13: (-15.764, -1.5986e-01, 1.1949e-01, -5.1554e-02, 1.4217e-02, -2.4711e-03, 2.4476e-04, -1.0438e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11333859B2/embodiment-1")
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
