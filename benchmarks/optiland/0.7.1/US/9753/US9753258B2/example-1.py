"""US9753258B2/example-1: miniature camera lens, 6 elements, 7.03 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.03 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.646, None),  # 1: stop
    (3.175, 0.943, (1.544, 55.57)),
    (-98.729, 0.109, None),
    (INF, 0.351, (1.535, 55.66)),
    (INF, 0.022, None),  # 5
    (6.603, 0.289, (1.639, 23.25)),
    (3.216, 0.631, None),
    (19.738, 1.216, (1.535, 55.66)),
    (-25.172, 0.792, None),
    (-8.048, 0.58, (1.535, 55.66)),  # 10
    (-3.251, 0.03, None),
    (-99.0, 1.296, (1.614, 25.58)),
    (99.0, 0.559, None),
    (-20.796, 0.721, (1.535, 55.66)),
    (3.511, 0.34, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.672, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 4.87e-04, -5.001e-04, 1.85e-04, -3.162e-05, 0.0, 0.0, 0.0),
    3: (0.0, 2.1e-03, 2.055e-04, 1.4e-05, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.609e-03, 4.134e-04, 2.233e-05, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 6.019e-04, 1.645e-03, -1.097e-03, 1.287e-04, 0.0, 0.0, 0.0),
    6: (0.0, -2.405e-02, 1.127e-02, -3.448e-03, 3.769e-04, 0.0, 0.0, 0.0),
    7: (0.0, -2.769e-02, 1.131e-02, -2.758e-03, 3.074e-04, 0.0, 0.0, 0.0),
    8: (0.0, -9.204e-03, -1.415e-03, 3.679e-04, -1.296e-04, 0.0, 0.0, 0.0),
    9: (0.0, -8.98e-03, -1.524e-03, -1.981e-04, 9.885e-06, 0.0, 0.0, 0.0),
    10: (0.0, -6.099e-04, 1.677e-03, -2.87e-04, -5.168e-05, 0.0, 0.0, 0.0),
    11: (-0.8012, -2.727e-04, 5.831e-03, -8.697e-04, 3.187e-05, 0.0, 0.0, 0.0),
    12: (0.0, -1.084e-02, 3.56e-03, -1.245e-03, 1.835e-04, -9.956e-06, 0.0, 0.0),
    13: (0.0, 1.064e-03, -3.51e-03, 8.101e-04, -1.052e-04, 8.637e-06, -4.124e-07, 8.502e-09),
    14: (0.0, -2.54e-02, 1.397e-03, 3.713e-04, -5.416e-05, 2.75e-06, -5.223e-08, 1.266e-10),
    15: (-6.464, -2.166e-02, 3.022e-03, -2.665e-04, 1.442e-05, -4.439e-07, 5.879e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753258B2/example-1")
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
