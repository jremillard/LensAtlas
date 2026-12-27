"""US11774711B2/embodiment-5: wide-angle lens, 5 elements, 2.53 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.53 / 2.28
HALF_FIELD = 50.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.043, None),  # 1: stop
    (3.155, 0.383, (1.5445, 55.99)),
    (7.148, 0.145, None),
    (4.606, 0.429, (1.6612, 20.5)),
    (5.043, 0.244, None),  # 5
    (-6.501, 0.785, (1.5445, 55.99)),
    (-1.14, 0.03, None),
    (3.274, 0.28, (1.6612, 20.5)),
    (3.134, 0.292, None),
    (1.324, 0.326, (1.6397, 23.5)),  # 10
    (0.804, 0.569, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (18.532, -1.5648e-01, 1.48e-01, -3.8173e+00, 2.4641e+01, -8.8895e+01, 1.587e+02, -1.1588e+02, 0.0, 0.0),
    3: (8.7807, -3.4979e-01, 1.3745e-01, -1.8747e+00, 5.5951e+00, -9.8352e+00, 7.9613e+00, -1.5373e+00, 0.0, 0.0),
    4: (-32.566, -3.1119e-01, -4.0509e-01, 5.9004e-01, -4.3898e+00, 1.1523e+01, -1.4514e+01, 7.6678e+00, 0.0, 0.0),
    5: (-0.30259, -7.2077e-02, -1.741e-01, 2.7538e-01, -1.0642e+00, 2.5293e+00, -3.2084e+00, 2.0264e+00, -5.1105e-01, 0.0),
    6: (16.637, -4.5512e-03, 3.65e-01, -5.4031e-01, 4.9858e-01, -3.1169e-01, 1.2446e-01, -2.6693e-02, 0.0, 0.0),
    7: (-0.50472, -3.1207e-01, 1.7359e+00, -4.6656e+00, 8.5729e+00, -1.0671e+01, 8.9168e+00, -4.7e+00, 1.387e+00, -1.7311e-01),
    8: (-98.783, 2.5187e-01, -1.2738e-01, -4.085e-01, 8.775e-01, -8.6274e-01, 4.6922e-01, -1.3586e-01, 1.6286e-02, 0.0),
    9: (0.67487, 4.7753e-01, -1.0359e+00, 1.2634e+00, -1.0369e+00, 5.6653e-01, -2.0087e-01, 4.4131e-02, -5.4423e-03, 2.8767e-04),
    10: (-0.82749, -1.645e-02, -3.9374e-01, 4.054e-01, -2.2342e-01, 8.185e-02, -2.0533e-02, 3.3395e-03, -3.12e-04, 1.2566e-05),
    11: (-1.018, -3.7069e-01, 9.1242e-02, 3.487e-02, -4.3239e-02, 1.9394e-02, -4.8842e-03, 7.1809e-04, -5.7436e-05, 1.9283e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11774711B2/embodiment-5")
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
