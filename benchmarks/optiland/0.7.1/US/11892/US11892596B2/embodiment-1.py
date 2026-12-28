"""US11892596B2/embodiment-1: miniature camera lens, 7 elements, 8.8 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.8 / 2.2
HALF_FIELD = 24.335

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1: stop
    (3.155, 0.916, (1.5444, 55.82)),
    (204.011, 0.616, None),
    (17.523, 0.237, (1.67, 19.39)),
    (4.865, 0.767, None),  # 5
    (-26.13, 0.491, (1.67, 19.39)),
    (-25.149, 0.81, None),
    (13.007, 0.548, (1.5346, 55.7)),
    (-295.204, 1.057, None),
    (-25.926, 0.74, (1.5844, 28.22)),  # 10
    (-10.362, 0.03, None),
    (3.892, 0.579, (1.5346, 55.7)),
    (2.93, 1.008, None),
    (-15.964, 0.524, (1.5346, 55.7)),
    (7.684, 0.256, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.713, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.047598, 1.5706e-04, 1.6866e-05, -6.8053e-05, 5.3119e-05, -2.3234e-05, 5.3196e-06, -6.3001e-07, 3.6655e-08, -8.2962e-10),
    3: (90.0, 1.0366e-03, -1.0012e-04, -4.8188e-05, 8.079e-05, -4.4972e-05, 1.3106e-05, -2.0225e-06, 1.5255e-07, -4.4062e-09),
    4: (-4.1333, -2.1713e-03, 2.1349e-03, 3.2357e-04, -3.6694e-04, 1.3727e-04, -2.2994e-05, 1.1246e-06, 0.0, 0.0),
    5: (-1.5786, -3.4329e-04, 3.0287e-03, -1.8315e-04, 6.0105e-04, -6.7824e-04, 4.1639e-04, -1.3963e-04, 2.564e-05, -2.0491e-06),
    6: (-90.0, -1.6114e-02, -4.0241e-04, 6.1529e-04, -8.0406e-05, 3.599e-06, 1.2047e-05, -1.5413e-06, 0.0, 0.0),
    7: (59.859, -1.4704e-02, 1.9382e-04, 5.601e-04, -1.2357e-04, 1.3176e-05, 4.9324e-06, -9.3669e-07, 0.0, 0.0),
    8: (22.058, -9.5132e-03, -2.5441e-04, 6.4189e-04, -1.9648e-04, 2.7356e-05, -1.3618e-06, 9.4514e-09, 0.0, 0.0),
    9: (90.0, -9.003e-03, -7.6875e-04, 8.6549e-04, -2.6629e-04, 4.1609e-05, -4.1319e-06, 3.4465e-07, -1.4813e-08, 0.0),
    10: (-92.798, 5.1887e-03, -9.3424e-03, 3.1119e-03, -6.7805e-04, 6.7543e-05, 1.6098e-06, -1.2008e-06, 9.0996e-08, 0.0),
    11: (10.457, 7.7447e-04, -7.7153e-03, 3.2902e-03, -8.7139e-04, 1.5267e-04, -2.0567e-05, 2.3124e-06, -1.9209e-07, 7.947e-09),
    12: (-3.2776, -4.0756e-02, 4.1151e-03, -2.9955e-04, -9.4798e-05, 5.8731e-05, -1.6505e-05, 2.563e-06, -2.1534e-07, 7.7487e-09),
    13: (-5.3705, -1.9463e-02, 3.9265e-03, -1.21e-03, 3.1101e-04, -5.7056e-05, 7.5215e-06, -6.4594e-07, 3.0767e-08, -6.0344e-10),
    14: (8.6038, -3.6051e-02, 9.4937e-03, -6.9784e-04, -3.7122e-04, 1.2963e-04, -1.8372e-05, 1.3484e-06, -5.0457e-08, 7.6237e-10),
    15: (0.16954, -4.0436e-02, 1.0073e-02, -1.9513e-03, 2.2517e-04, -1.2335e-05, -3.2347e-08, 3.8168e-08, -1.5794e-09, 1.692e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892596B2/embodiment-1")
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
