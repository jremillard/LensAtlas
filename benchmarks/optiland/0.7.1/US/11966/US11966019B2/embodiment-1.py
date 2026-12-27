"""US11966019B2/embodiment-1: miniature camera lens, 8 elements, 8.131 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.131 / 2.4
HALF_FIELD = 20.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3, None),  # 1: stop
    (2.99, 0.858, (1.5444, 55.82)),
    (-63.335, 0.205, None),
    (5.98, 0.465, (1.661, 20.53)),
    (3.871, 0.211, None),  # 5
    (24.734, 0.417, (1.5444, 55.82)),
    (-13.028, 0.686, None),
    (-4.692, 0.3, (1.64, 23.54)),
    (15.638, 1.162, None),
    (6.257, 0.409, (1.5661, 37.71)),  # 10
    (10.893, 0.539, None),
    (63.619, 0.302, (1.5444, 55.82)),
    (-168.838, 0.1, None),
    (-1477.846, 0.897, (1.661, 20.53)),
    (-6.457, 0.05, None),  # 15
    (2.815, 0.358, (1.5346, 55.69)),
    (1.529, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 1.047, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.35967, 5.9181e-04, -1.7125e-04, 4.647e-04, -6.9021e-04, 5.0202e-04, -2.3201e-04, 6.5163e-05, -1.0313e-05, 6.7955e-07),
    3: (-99.0, -6.3174e-03, 1.4006e-02, -1.4928e-02, 1.071e-02, -5.3957e-03, 1.8765e-03, -4.2935e-04, 5.7707e-05, -3.4366e-06),
    4: (-32.928, -5.4481e-03, 1.7426e-02, -2.099e-02, 1.4351e-02, -6.0463e-03, 1.5314e-03, -1.9242e-04, 5.1081e-07, 1.9803e-06),
    5: (-11.702, -6.3887e-03, 2.0953e-02, -2.4266e-02, 1.3394e-02, -1.9727e-03, -1.8734e-03, 1.1722e-03, -2.6477e-04, 2.1448e-05),
    6: (73.886, -1.3718e-02, 2.1487e-02, -1.7285e-02, 7.887e-03, 2.0605e-04, -2.2582e-03, 1.1108e-03, -2.0241e-04, 7.6825e-06),
    7: (36.023, -9.4975e-03, 1.0167e-02, -6.1143e-03, 2.4175e-03, 8.8974e-04, -1.9307e-03, 1.1665e-03, -3.1587e-04, 3.0305e-05),
    8: (0.35329, -9.2651e-03, 1.4531e-02, -1.5579e-02, 1.4392e-02, -1.4159e-02, 1.1724e-02, -6.2651e-03, 1.8621e-03, -2.3783e-04),
    9: (91.819, -2.0304e-03, 1.261e-02, -1.4877e-02, 1.5706e-02, -1.6174e-02, 1.279e-02, -6.3733e-03, 1.7594e-03, -2.0742e-04),
    10: (-58.26, 2.03e-02, -3.5809e-02, 3.0161e-02, -1.8169e-02, 6.9482e-03, -1.5274e-03, 9.0969e-05, 3.6756e-05, -6.072e-06),
    11: (-99.0, 1.5164e-02, -4.2221e-02, 2.6107e-02, -5.5517e-03, -3.3064e-03, 2.9318e-03, -1.01e-03, 1.771e-04, -1.2735e-05),
    12: (-48.931, 8.9828e-02, -8.1619e-02, 1.0846e-02, 9.0306e-03, -3.7501e-03, -1.0165e-04, 3.5445e-04, -8.198e-05, 6.3286e-06),
    13: (-99.0, 9.3976e-02, -4.4707e-02, -4.007e-02, 5.3534e-02, -2.8831e-02, 8.8425e-03, -1.6011e-03, 1.5916e-04, -6.6792e-06),
    14: (-99.0, 9.535e-03, -1.1949e-02, 4.3769e-04, 7.2766e-03, -6.1372e-03, 2.3711e-03, -4.9339e-04, 5.3484e-05, -2.3669e-06),
    15: (-0.65521, 1.6062e-02, -3.4807e-02, 2.8299e-02, -1.2765e-02, 3.4172e-03, -5.6667e-04, 5.8145e-05, -3.5044e-06, 1.0021e-07),
    16: (-18.897, -6.8525e-02, 1.5558e-03, 1.599e-02, -9.0052e-03, 2.4762e-03, -3.9127e-04, 3.6037e-05, -1.7918e-06, 3.6959e-08),
    17: (-6.2368, -6.111e-02, 1.8515e-02, -2.6784e-03, -2.7722e-04, 2.1223e-04, -4.5941e-05, 5.3812e-06, -3.4355e-07, 9.4028e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11966019B2/embodiment-1")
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
