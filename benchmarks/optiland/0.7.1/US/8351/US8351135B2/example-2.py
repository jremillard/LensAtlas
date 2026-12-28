"""US8351135B2/example-2: wide-angle lens, 4 elements, 2.553 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 169.8
STOP = 3
EPD = 2.553 / 2.79

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (-3.116, 2.497, (1.5362, 56)),  # 1
    (-3.276, 1.476, None),
    (INF, 0.149, None),  # 3: stop
    (5.549, 2.3, (1.5362, 56)),
    (-0.705, 0.089, None),  # 5
    (-0.467, 0.351, (1.6381, 23.2)),
    (-0.748, 0.094, None),
    (2.944, 0.7, (1.5362, 56)),
    (1.198, 1.027, None),
    (INF, 0.3, (1.5182, 64.1)),  # 10
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-0.6081996, 6.285661e-03, 1.966354e-02, -3.6029e-03, -2.080988e-03, 6.162299e-04, 1.93363e-04, -9.744897e-05, 1.088451e-05, 4.305125e-08, 8.780913e-09, -1.018979e-09, -1.005938e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.2289463, 9.739649e-03, 1.52362e-02, -4.187003e-03, -3.426067e-03, 1.886967e-03, -1.15282e-04, -9.707888e-05, 1.801423e-05, -1.569166e-07, -1.664448e-07, -5.35346e-08, 2.625384e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (32.64977, 5.10836e-02, -2.917914e-01, 4.529668e-01, -1.01322e-01, -4.905645e-01, -2.741018e-02, 5.646013e-01, -7.111765e-01, 2.837444e-01, 1.367736e+00, -3.459931e-02, -1.470105e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-4.382133, 1.20484e-01, -2.685104e-01, -2.639177e-02, 5.987114e-02, 2.435392e-02, -9.67433e-03, -3.595936e-02, 4.605455e-02, -1.082159e-03, -1.358049e-02, -7.470502e-03, 6.700324e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.138252, 1.906354e-01, -4.377522e-01, 1.110148e+00, -1.919723e+00, 2.033499e+00, -1.25881e+00, 4.045234e-01, -5.150894e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-4.230202, 2.081562e-01, -5.957247e-01, 1.629386e+00, -2.874384e+00, 3.351828e+00, -2.286318e+00, 8.190361e-01, -1.226978e-01, 1.093076e-04, 2.70037e-04, 8.577017e-05, 1.055193e-04, -1.649584e-05, -2.193369e-05, -1.104703e-07, 9.872884e-06, 6.031608e-06, -4.335315e-06),
    8: (-11.00011, 1.475497e-01, -3.114749e-01, 4.455308e-01, -7.727758e-01, 8.625222e-01, -5.134029e-01, 1.575955e-01, -2.02704e-02, -2.157256e-04, -4.754865e-06, 4.429574e-05, 1.110386e-05, 9.693166e-06, 2.060412e-06, -3.94755e-07, -6.097012e-06, 3.330207e-06, -4.961011e-07),
    9: (-1.07256099, -1.334787e-01, -9.181204e-02, 7.157041e-02, -2.907846e-02, 1.109579e-02, 2.010223e-03, -3.018698e-03, 4.414414e-04, -4.768385e-04, 3.314526e-04, -4.492814e-05, 6.615712e-05, -3.076384e-05, -9.007137e-06, 7.120269e-06, -2.656497e-06, 9.447924e-07, -1.398644e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8351135B2/example-2")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterialE(*glass) if glass else "air",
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
