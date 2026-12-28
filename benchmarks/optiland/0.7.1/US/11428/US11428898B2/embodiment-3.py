"""US11428898B2/embodiment-3: miniature camera lens, 6 elements, 3.352 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.352 / 2.15
HALF_FIELD = 44.335

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08, None),  # 1: stop
    (2.235, 0.386, (1.5445, 55.99)),
    (81.002, 0.126, None),
    (-51.505, 0.62, (1.5445, 55.99)),
    (-74.021, 0.063, None),  # 5
    (10.693, 0.21, (1.6613, 20.37)),
    (7.028, 0.272, None),
    (-3.709, 0.399, (1.5352, 56.09)),
    (-1.906, 0.153, None),
    (-0.777, 0.288, (1.6713, 19.24)),  # 10
    (-1.125, 0.03, None),
    (1.117, 0.945, (1.5352, 56.09)),
    (1.124, 1.029, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.0712, -5.6579e-02, -3.2467e-02, 8.7871e-02, -2.69e-01, -2.6293e-01, 1.3498e+00, -1.1609e+00),
    3: (115.0, -4.2262e-02, 2.5323e-02, -1.8923e-01, 1.3067e-01, -1.18e-01, 2.5322e-01, -3.8346e-01),
    4: (-100.29, 6.4842e-03, -1.6962e-02, 9.0944e-02, -2.9024e-01, -8.1291e-01, 2.6433e+00, -2.1163e+00),
    5: (-100.06, -6.8876e-02, -8.702e-02, -2.2319e-02, 1.6869e-01, -3.102e-01, 4.511e-02, 1.0081e-01),
    6: (74.87, -1.6088e-01, -1.3383e-01, -5.9125e-02, 1.7414e-01, 7.0642e-02, -1.7641e-01, 8.6761e-02),
    7: (-0.68545, -5.5565e-02, -8.6373e-02, -1.29e-02, 4.8293e-02, 2.542e-02, -5.0642e-02, 3.0259e-02),
    8: (-10.074, -1.0521e-01, 3.8586e-02, -3.1209e-04, -6.1202e-02, -4.1579e-02, 7.7504e-02, -1.0656e-02),
    9: (1.3465, -1.0305e-01, 5.9476e-02, 1.7832e-02, 1.202e-03, 8.1158e-03, 5.5423e-03, -9.6508e-04),
    10: (-5.586, -1.0851e-02, -2.61e-03, 1.08e-02, -1.0691e-03, -5.6255e-03, -2.6066e-03, 1.2944e-03),
    11: (-3.9853, 4.7369e-02, -1.5807e-02, -1.943e-03, 1.1409e-04, 1.8625e-04, 4.7241e-05, 5.9942e-06),
    12: (-8.0618, -6.7363e-02, 1.0555e-02, 1.2407e-04, -4.9041e-05, -8.8672e-06, -2.8498e-06, 5.209e-07),
    13: (-4.5376, -3.6549e-02, 6.9495e-03, -9.4122e-04, 5.5636e-05, -4.3976e-07, -5.8081e-08, -5.3852e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11428898B2/embodiment-3")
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
