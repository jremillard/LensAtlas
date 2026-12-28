"""US11061205B2/embodiment-3: miniature camera lens, 6 elements, 3.927 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.927 / 1.9
HALF_FIELD = 41.805

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.179, None),  # 1: stop
    (2.415, 0.391, (1.459, 35.598)),
    (2.786, 0.07, None),
    (4.189, 0.456, (1.68, 48.561)),
    (30.97, 0.044, None),  # 5
    (6.295, 0.65, (1.707, 20.461)),
    (3.091, 0.204, None),
    (7.621, 0.35, (1.693, 70.015)),
    (-11.232, 0.471, None),
    (-3.67, 0.267, (1.702, 40.028)),  # 10
    (-7.675, 0.282, None),
    (1.199, 0.785, (1.615, 39.971)),
    (1.246, 0.667, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.663, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.31902, -1.5896751e-02, 3.828901e-03, -1.4408759e-02, 1.3543529e-02, -1.0259923e-02, 3.735346e-03, -1.102772e-03),
    3: (3.2617, -2.4983959e-02, -4.6704887e-02, 3.9447921e-02, 5.838062e-03, -1.3925007e-02, 2.524789e-03, -2.355692e-03),
    4: (7.5205, 2.3960399e-02, -3.690794e-02, 3.400067e-03, 4.2630364e-02, -2.4139721e-02, -9.28331e-04, -1.6503e-05),
    5: (-2364.2, -2.0051392e-02, 2.3590107e-02, -1.1882427e-01, 7.7000858e-02, 1.4927634e-02, -1.5112994e-02, -6.1741e-05),
    6: (19.61, -1.0004512e-01, 5.405033e-03, -4.0118726e-02, -3.3158486e-02, 8.6630665e-02, -3.0945003e-02, 5.21193e-04),
    7: (-17.127, -5.471054e-03, 3.4988149e-02, -1.3979597e-01, 1.9353905e-01, -1.2982521e-01, 3.2124035e-02, -4.44628e-04),
    8: (-44.057, -2.3008686e-02, -4.963476e-03, 6.863315e-02, -6.1349287e-02, -2.936645e-03, 2.6453272e-02, -1.0693382e-02),
    9: (52.064, -1.6371054e-02, -7.4397929e-02, 1.2766657e-01, -9.7341283e-02, 4.1618524e-02, -7.348737e-03, -2.06263e-04),
    10: (-25.576, 1.0604876e-01, -2.9134818e-01, 3.9391704e-01, -4.3851139e-01, 3.0486485e-01, -1.1615368e-01, 1.7964381e-02),
    11: (10.635, -1.1926273e-01, 2.0813538e-01, -2.6234632e-01, 1.7470821e-01, -6.5141812e-02, 1.27e-02, -9.74e-04),
    12: (-6.5457, -1.1926273e-01, 2.9241566e-02, -3.488113e-03, 3.8952e-05, 4.57e-05, 2.58e-06, -1.05e-06),
    13: (-6.1773, -1.2643371e-01, 1.7939861e-02, -2.739229e-03, 1.78312e-04, 2.23e-06, -7.39e-07, 1.51e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11061205B2/embodiment-3")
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
