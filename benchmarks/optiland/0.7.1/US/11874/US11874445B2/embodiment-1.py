"""US11874445B2/embodiment-1: miniature camera lens, 8 elements, 6.447 mm, f/2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.447 / 2.99
HALF_FIELD = 26.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.332, None),  # 1: stop
    (1.896, 0.623, (1.5444, 55.82)),
    (-10.762, 0.1, None),
    (-10.157, 0.22, (1.64, 23.54)),
    (49.567, 0.119, None),  # 5
    (-30.174, 0.22, (1.5444, 55.82)),
    (6.093, 0.129, None),
    (-11.207, 0.476, (1.5444, 55.82)),
    (-8.273, 0.1, None),
    (23.497, 0.348, (1.5444, 55.82)),  # 10
    (-9.951, 0.1, None),
    (-3.381, 0.563, (1.64, 23.54)),
    (-4.143, 0.164, None),
    (-7.428, 1.246, (1.5444, 55.82)),
    (24.418, 1.005, None),  # 15
    (4.817, 0.4, (1.535, 55.71)),
    (1.84, 0.556, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.147, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.15659, 8.7248e-05, 1.784e-02, -6.0721e-02, 1.263e-01, -1.4799e-01, 8.8861e-02, -2.2739e-02, 0.0),
    3: (-37.77, -5.1627e-02, 1.1856e-01, -2.0611e-01, 3.1295e-01, -3.4237e-01, 2.1301e-01, -5.5915e-02, 0.0),
    4: (-32.802, -4.9322e-02, 1.4098e-01, -2.7196e-01, 4.7335e-01, -5.3207e-01, 3.4657e-01, -9.6294e-02, 0.0),
    5: (-99.0, 8.7611e-02, -1.7781e-01, 2.8068e-01, -2.6958e-01, 1.9381e-01, -5.7793e-02, -1.7831e-04, 0.0),
    6: (-99.0, 8.0332e-02, -5.0505e-01, 1.1902e+00, -1.7821e+00, 1.7484e+00, -1.0125e+00, 2.6203e-01, 0.0),
    7: (-99.0, 3.9628e-02, -5.2921e-01, 1.5305e+00, -2.4348e+00, 2.3548e+00, -1.3443e+00, 3.4641e-01, 0.0),
    8: (94.025, 3.9366e-02, -2.8855e-01, 7.7593e-01, -1.2366e+00, 1.1342e+00, -5.9927e-01, 1.5139e-01, 0.0),
    9: (-3.9219, 6.3287e-02, -1.8008e-01, 3.843e-01, -7.6839e-01, 8.2693e-01, -4.3138e-01, 9.1113e-02, 0.0),
    10: (-99.0, -3.975e-03, -1.9759e-01, 6.0299e-01, -1.2134e+00, 1.3649e+00, -7.7422e-01, 1.727e-01, 0.0),
    11: (44.181, 3.602e-02, -4.1278e-01, 7.3833e-01, -7.9879e-01, 6.2581e-01, -3.1733e-01, 7.1609e-02, 0.0),
    12: (3.1599, 1.388e-01, -4.2416e-01, 5.3944e-01, -2.137e-01, -1.3782e-01, 1.5461e-01, -3.7922e-02, 0.0),
    13: (-13.013, 5.3289e-02, -1.9605e-01, 2.1361e-01, -3.9282e-02, -8.2799e-02, 5.7423e-02, -1.0333e-02, 0.0),
    14: (-17.203, -2.87e-02, -1.2811e-01, 1.0613e-01, 1.1344e-02, -5.639e-02, 2.5271e-02, -3.07e-03, 0.0),
    15: (99.0, -3.1024e-02, 1.0632e-02, -6.4188e-03, 3.1092e-03, -5.0116e-04, -1.6824e-05, 6.9769e-06, 0.0),
    16: (2.9285, -2.0611e-01, 6.4318e-02, 1.8748e-02, -2.8247e-02, 1.1802e-02, -2.4327e-03, 2.5295e-04, -1.0672e-05),
    17: (-3.543, -2.0068e-01, 1.1028e-01, -3.8859e-02, 8.5444e-03, -1.1656e-03, 9.1899e-05, -3.2159e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11874445B2/embodiment-1")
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
