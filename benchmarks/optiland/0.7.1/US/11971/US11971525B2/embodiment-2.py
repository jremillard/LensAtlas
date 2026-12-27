"""US11971525B2/embodiment-2: miniature camera lens, 8 elements, 6.14 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.14 / 1.86
HALF_FIELD = 23.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.843, None),  # 1: stop
    (1.862, 0.948, (1.5444, 55.82)),
    (28.909, 0.06, None),
    (32.557, 0.394, (1.5444, 55.82)),
    (-8.467, 0.03, None),  # 5
    (-58.733, 0.24, (1.6701, 19.39)),
    (2.384, 0.13, None),
    (1.877, 0.28, (1.64, 23.54)),
    (2.668, 0.211, None),
    (96.645, 0.24, (1.5444, 55.82)),  # 10
    (4.416, 0.438, None),
    (-861.451, 0.372, (1.6701, 19.39)),
    (-12.815, 0.589, None),
    (3.667, 0.24, (1.5444, 55.82)),
    (2.666, 0.444, None),  # 15
    (-34.715, 0.55, (1.5444, 55.82)),
    (10.081, 0.303, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.389, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.06367, -8.93e-03, 2.6799e-03, 2.2823e-03, -7.9993e-03, 7.0315e-03, -3.5488e-03, 1.0969e-03, -2.0855e-04, 1.6274e-05),
    3: (270.58, 1.8266e-02, 2.1752e-03, -7.5123e-04, -4.2062e-04, -1.5122e-04, -2.0117e-05, 1.6477e-05, 4.7623e-08, 8.8584e-08),
    4: (256.88, 2.186e-02, 1.6422e-03, -3.2883e-04, -7.2669e-05, 1.2955e-04, 5.8841e-05, -1.4656e-05, -4.1243e-07, 4.5565e-07),
    5: (-212.16, -2.6096e-02, 3.4649e-02, -1.9173e-02, 1.1096e-02, -7.6461e-03, 5.2337e-03, -2.2428e-03, 5.0713e-04, -4.9398e-05),
    6: (-295.37, -1.535e-02, 2.9515e-02, -1.3225e-02, 1.2931e-02, -1.8301e-02, 1.5313e-02, -7.1631e-03, 1.7991e-03, -1.879e-04),
    7: (1.0296, -1.1804e-01, 8.0873e-02, -5.2241e-02, 5.7808e-02, -8.7626e-02, 8.0717e-02, -4.5581e-02, 1.4357e-02, -1.8305e-03),
    8: (-0.19635, -1.4735e-01, 2.3129e-02, 1.5315e-02, 2.8731e-03, -1.0326e-01, 1.3623e-01, -7.6024e-02, 2.0702e-02, -2.3292e-03),
    9: (-18.99, 1.6307e-02, -3.8173e-02, -1.3073e-01, 7.6394e-01, -1.7215e+00, 2.3029e+00, -1.8391e+00, 8.2002e-01, -1.5658e-01),
    10: (-678.61, -1.0321e-01, 5.774e-02, 3.1032e-01, -7.5407e-01, 1.2097e+00, -1.3809e+00, 1.0368e+00, -4.3297e-01, 7.3589e-02),
    11: (-65.447, -3.5251e-02, 1.7845e-01, -4.0511e-01, 1.1679e+00, -2.4717e+00, 3.4175e+00, -2.8982e+00, 1.3611e+00, -2.6869e-01),
    12: (-720.26, -9.9865e-02, -6.1167e-02, 2.5483e-01, -6.7465e-01, 1.0515e+00, -1.0439e+00, 6.605e-01, -2.5368e-01, 4.6198e-02),
    13: (88.011, -8.949e-02, 3.2862e-02, -9.0519e-02, 1.8095e-01, -2.4095e-01, 1.9996e-01, -9.7047e-02, 2.4147e-02, -2.0995e-03),
    14: (-60.341, -1.4906e-01, 2.4076e-03, 8.4045e-02, -2.7571e-01, 3.323e-01, -2.0025e-01, 6.594e-02, -1.1336e-02, 7.944e-04),
    15: (-28.09, -1.9174e-01, 1.9808e-01, -2.1647e-01, 1.0455e-01, -4.2029e-03, -1.5198e-02, 6.1294e-03, -1.0031e-03, 6.2262e-05),
    16: (156.97, -3.0417e-01, 4.2829e-01, -3.7309e-01, 2.0808e-01, -7.5644e-02, 1.8042e-02, -2.7521e-03, 2.4592e-04, -9.8671e-06),
    17: (17.949, -2.9043e-01, 3.2557e-01, -2.679e-01, 1.5534e-01, -6.2192e-02, 1.6535e-02, -2.7641e-03, 2.6203e-04, -1.0721e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11971525B2/embodiment-2")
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
