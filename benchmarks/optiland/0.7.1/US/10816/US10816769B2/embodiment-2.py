"""US10816769B2/embodiment-2: miniature camera lens, 6 elements, 3.421 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.421 / 2.2
HALF_FIELD = 40.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.11, None),  # 1: stop
    (1.959, 0.215, (1.671, 19.243)),
    (1.331, 0.089, None),
    (2.126, 0.266, (1.801, 34.967)),
    (4.514, 0.073, None),  # 5
    (2.638, 0.448, (1.545, 55.987)),
    (-297.917, 0.494, None),
    (-5.608, 0.368, (1.535, 56.115)),
    (-2.229, 0.434, None),
    (-0.68, 0.227, (1.671, 19.243)),  # 10
    (-0.962, 0.03, None),
    (1.51, 0.93, (1.535, 56.115)),
    (1.429, 0.817, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.3414, -1.4957e-01, 1.7091e-01, -2.0809e-01, 1.5634e-01, 7.8422e-02, -1.268e-01, 1.29e-02),
    3: (-2.885, -1.5179e-01, 2.4342e-01, -1.0249e-01, -3.6718e-01, 1.8105e-01, 7.3246e-01, -6.3368e-01),
    4: (3.6148, -1.2961e-01, 1.8165e-01, -2.1895e-01, -1.0451e-01, -7.0732e-02, -1.7436e-01, 3.3136e-01),
    5: (-127.55, 1.1265e-01, 2.1722e-02, 9.955e-02, -2.7711e-01, -3.0429e-01, 2.7603e-01, 1.9046e-01),
    6: (4.7374, -9.7605e-02, 2.4951e-01, -3.051e-01, -5.1433e-02, 1.1438e-01, 1.1065e-01, -2.1707e-01),
    7: (0.0, -9.3432e-02, -3.0579e-02, -3.6235e-02, -5.5872e-03, -2.028e-02, 7.4155e-02, -1.1073e-01),
    8: (-0.72381, -1.4032e-01, -7.4584e-02, -3.2743e-02, -3.1215e-02, 3.2032e-02, 3.671e-02, 7.2584e-03),
    9: (2.5884, -7.3588e-02, 7.3773e-03, -1.9382e-02, -1.0536e-02, 3.3546e-02, 3.1925e-02, -1.7224e-02),
    10: (-3.3811, -7.4642e-02, -2.8013e-03, -1.4914e-02, 1.017e-02, 1.0891e-02, -1.4807e-03, -6.5319e-03),
    11: (-3.1751, -1.7868e-02, -1.2705e-02, 7.0942e-03, 2.5108e-03, 1.0671e-03, 6.7301e-04, -2.5984e-04),
    12: (-12.393, -1.1768e-01, 1.7634e-02, 7.726e-04, 1.0525e-04, -1.606e-05, -2.4402e-05, 3.6937e-06),
    13: (-4.846, -5.6094e-02, 1.3147e-02, -2.2241e-03, 1.5427e-04, 1.599e-06, -8.3987e-07, 2.5076e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10816769B2/embodiment-2")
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
