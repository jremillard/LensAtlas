"""US9261675B2/example-5: miniature camera lens, 5 elements, 3.785 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.785 / 2.24
HALF_FIELD = 37.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (1.575, 0.503, (1.544, 55.57)),
    (-7.04, 0.052, None),
    (-5.791, 0.254, (1.639, 23.25)),
    (4.8, 0.326, None),  # 5
    (3.916, 0.25, (1.639, 23.25)),
    (3.735, 0.467, None),
    (-2.103, 0.525, (1.535, 55.66)),
    (-0.78, 0.244, None),
    (-6.895, 0.377, (1.535, 55.66)),  # 10
    (1.249, 0.3, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.938, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.1114, -4.362e-02, 6.795e-02, -3.181e-01, 4.234e-01, -3.53e-01, 5.217e-02),
    3: (0.0, -8.721e-02, 5.643e-01, -1.894e+00, 3.56e+00, -3.839e+00, 1.659e+00),
    4: (0.0, -7.797e-02, 9.163e-01, -2.731e+00, 5.022e+00, -5.225e+00, 2.233e+00),
    5: (-11.83, -1.207e-01, 5.684e-01, -1.53e+00, 2.517e+00, -2.548e+00, 1.019e+00),
    6: (0.0, -3.712e-01, 1.355e-01, -7.078e-01, 1.377e+00, -1.258e+00, 4.887e-01),
    7: (0.0, -2.566e-01, 5.763e-02, -1.211e-01, 1.276e-01, 1.418e-02, 1.85e-02),
    8: (0.0, -6.304e-02, 2.009e-01, -1.089e-01, -1.454e-01, 2.112e-01, -7.833e-02),
    9: (-2.718, -1.155e-01, 9.473e-02, 8.519e-03, 1.595e-02, -2.713e-02, 6.455e-03),
    10: (0.0, -1.596e-02, -1.659e-02, 1.091e-02, -2.894e-03, 3.632e-04, -1.432e-05),
    11: (-10.6, -8.879e-02, 3.504e-02, -1.211e-02, 2.34e-03, -2.281e-04, 5.06e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261675B2/example-5")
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
