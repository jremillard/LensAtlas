"""US11493738B2/embodiment-1: miniature camera lens, 5 elements, 3.279 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.279 / 2
HALF_FIELD = 39.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.175, None),  # 1: stop
    (1.419, 0.541, (1.5444, 55.82)),
    (25.403, 0.083, None),
    (-18.811, 0.236, (1.661, 20.53)),
    (5.919, 0.224, None),  # 5
    (7.414, 0.319, (1.6153, 25.94)),
    (4.61, 0.204, None),
    (-3.255, 0.713, (1.5444, 55.82)),
    (-1.129, 0.352, None),
    (2.919, 0.453, (1.5346, 55.69)),  # 10
    (0.956, 0.35, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.582, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-17.763, 7.0217e-01, -2.0308e+00, 4.8646e+00, -7.0437e+00, -2.1361e-01, 2.3558e+01, -4.8721e+01, 4.5382e+01, -1.69e+01),
    3: (-13831.0, -2.1603e-02, -4.0746e-01, 1.837e+00, -4.8879e+00, 2.4672e+00, 1.9739e+01, -5.7973e+01, 6.8491e+01, -3.0852e+01),
    4: (205.76, -3.9786e-02, 4.4662e-01, -6.6149e-01, 8.697e-01, -3.9565e+00, 1.5368e+01, -3.2603e+01, 3.7477e+01, -1.7988e+01),
    5: (-96.675, 2.5482e-02, 2.0083e-01, 2.3137e-01, 5.4382e+00, -5.2581e+01, 2.0073e+02, -3.9993e+02, 4.1452e+02, -1.7662e+02),
    6: (16.504, -2.8677e-01, -1.0251e+00, 7.4261e+00, -2.7797e+01, 5.7857e+01, -5.3768e+01, -1.4376e+01, 6.9248e+01, -3.894e+01),
    7: (-250.82, 9.5426e-02, -1.2911e+00, 4.1918e+00, -8.2104e+00, 8.1102e+00, 1.9616e+00, -1.3362e+01, 1.2012e+01, -3.5678e+00),
    8: (1.3999, -2.2606e-02, 1.412e-02, -5.181e-01, 1.3305e+00, -1.7474e+00, 2.5865e+00, -2.807e+00, 1.3117e+00, -1.5423e-01),
    9: (-2.4837, -2.3101e-01, 4.5549e-01, -9.5226e-01, 1.2404e+00, -8.7956e-01, 1.8709e-01, 2.5694e-01, -2.205e-01, 5.1903e-02),
    10: (-104.15, -3.0592e-01, 2.05e-01, -8.6095e-02, 2.375e-02, -2.4879e-03, -5.3957e-04, 1.9026e-04, -2.2397e-05, 1.3076e-06),
    11: (-6.292, -1.454e-01, 8.9576e-02, -4.1054e-02, 1.2404e-02, -2.3319e-03, 2.2114e-04, 9.8162e-07, -1.9889e-06, 1.1091e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11493738B2/embodiment-1")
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
