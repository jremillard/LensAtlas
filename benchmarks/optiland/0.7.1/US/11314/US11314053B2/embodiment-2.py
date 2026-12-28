"""US11314053B2/embodiment-2: miniature camera lens, 6 elements, 3.767 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.767 / 2.02
HALF_FIELD = 40.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.045, None),  # 1: stop
    (2.187, 0.405, (1.5449, 55.93)),
    (-21.059, 0.02, None),
    (-45.78, 0.526, (1.5449, 55.93)),
    (-25.427, 0.114, None),  # 5
    (3.319, 0.215, (1.6713, 19.24)),
    (2.033, 0.347, None),
    (14.513, 0.3, (1.651, 21.51)),
    (6.408, 0.273, None),
    (-8.959, 0.661, (1.5449, 55.93)),  # 10
    (-1.15, 0.51, None),
    (-8.721, 0.368, (1.5449, 55.93)),
    (1.498, 0.751, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.085648, -4.8104e-02, -1.1149e-01, 6.4395e-02, 1.2728e-01, -5.8688e-01, 6.8515e-01, -2.5604e-01),
    3: (0.0, -9.4959e-03, -7.7134e-03, -6.1847e-02, 4.405e-02, -3.052e-03, 0.0, 0.0),
    4: (0.0, 9.9424e-02, 3.5909e-02, -1.5927e-02, 6.4896e-03, 9.3727e-03, -1.7734e-02, 7.4989e-03),
    5: (0.0, -2.0166e-03, -3.3325e-02, 1.9458e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.5367e-01, -7.8978e-03, 1.1231e-02, 1.3432e-02, 4.3524e-03, 1.8332e-02, -1.7332e-02),
    7: (-7.8751, -6.7473e-03, -2.4681e-02, 4.3268e-02, -6.344e-03, -9.4743e-04, 4.2692e-03, -1.2824e-03),
    8: (0.0, -1.6362e-01, 8.7751e-02, 7.7995e-03, -2.575e-02, -1.0075e-02, 1.855e-02, -7.0419e-03),
    9: (0.0, -1.7635e-01, 4.9615e-02, 3.3636e-03, -4.2702e-03, -3.3764e-03, 9.525e-04, 5.424e-04),
    10: (-109.26, -5.5942e-02, -3.9218e-02, 2.0997e-02, 9.5439e-04, -4.5397e-03, -4.478e-04, 7.779e-04),
    11: (-3.4452, -6.3113e-02, 2.2769e-02, -2.1839e-03, -1.4132e-03, 5.0734e-04, 3.6022e-04, -1.3887e-04),
    12: (0.0, -3.3303e-02, 8.2654e-03, -6.6166e-04, 3.0025e-05, -1.3285e-06, -9.3787e-08, 1.5224e-08),
    13: (-8.1829, -3.3452e-02, 5.9457e-03, -7.965e-04, 3.6058e-05, -2.4991e-07, -6.4563e-08, 1.536e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314053B2/embodiment-2")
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
