"""US12105264B2/embodiment-3: miniature camera lens, 5 elements, 2.872 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.872 / 2.43
HALF_FIELD = 44.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.005, None),  # 1: stop
    (2.502, 0.587, (1.5444, 55.82)),
    (-3.425, 0.262, None),
    (-6.145, 0.218, (1.661, 20.53)),
    (7.156, 0.109, None),  # 5
    (6.823, 0.333, (1.5661, 37.71)),
    (3.415, 0.185, None),
    (24.346, 0.699, (1.5444, 55.82)),
    (-0.81, 0.21, None),
    (79.874, 0.441, (1.5438, 56.03)),  # 10
    (0.773, 0.451, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.355, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.6524, -6.627e-02, -2.2112e-01, 8.7054e+00, -1.4215e+02, 1.0533e+03, -4.3065e+03, 1.0053e+04, -1.2596e+04, 6.5835e+03),
    3: (17.887, -4.85e-02, -4.1283e+00, 5.687e+01, -4.5078e+02, 2.164e+03, -6.3709e+03, 1.125e+04, -1.0927e+04, 4.4862e+03),
    4: (-41.958, -2.2515e-01, -4.7604e-01, -9.6641e-01, 3.5716e+01, -2.0626e+02, 6.0286e+02, -9.7402e+02, 8.255e+02, -2.8641e+02),
    5: (-0.26648, -6.1769e-02, -3.8744e-01, 1.996e+00, -1.9685e+00, -7.4754e+00, 2.72e+01, -3.7737e+01, 2.5105e+01, -6.6294e+00),
    6: (-547.11, -1.9794e-02, -9.1594e-01, 2.1586e+00, 2.3738e+00, -1.8387e+01, 3.3877e+01, -3.0059e+01, 1.3521e+01, -2.5623e+00),
    7: (-26.219, -1.2467e-01, -5.6266e-01, 1.3531e+00, -1.1774e+00, -2.1161e+00, 7.8716e+00, -1.0351e+01, 6.4757e+00, -1.5652e+00),
    8: (106.29, 1.2912e-01, -4.9281e-01, 8.7246e-01, -1.6922e+00, 2.4697e+00, -2.3233e+00, 1.3208e+00, -4.1588e-01, 5.5381e-02),
    9: (-0.72421, 5.8455e-01, -1.0265e+00, 2.0761e+00, -3.1337e+00, 3.1732e+00, -2.0175e+00, 7.7075e-01, -1.6205e-01, 1.4507e-02),
    10: (999.89, -2.356e-01, -4.6142e-02, 1.9858e-01, -1.5357e-01, 6.4168e-02, -1.5692e-02, 2.235e-03, -1.791e-04, 6.6265e-06),
    11: (-4.7513, -1.9097e-01, 1.3553e-01, -7.3408e-02, 3.0141e-02, -9.4141e-03, 2.1264e-03, -3.213e-04, 2.8556e-05, -1.1124e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12105264B2/embodiment-3")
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
