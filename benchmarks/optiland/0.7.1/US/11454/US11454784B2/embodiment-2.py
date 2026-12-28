"""US11454784B2/embodiment-2: miniature camera lens, 4 elements, 2.54 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.54 / 2.06
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.078, 0.47, (1.5444, 55.82)),
    (3.192, 0.286, None),
    (-6.006, 0.226, (1.661, 20.53)),
    (-16.016, 0.139, None),  # 5
    (-2.003, 0.472, (1.5444, 55.82)),
    (-0.924, 0.33, None),
    (1.531, 0.278, (1.5444, 55.82)),
    (0.703, 0.507, None),
    (INF, 0.11, (1.5168, 64.17)),  # 10
    (INF, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.8481, 7.8001e-01, -1.4237e+00, 1.6585e+00, 5.6533e+00, -3.445e+01, 7.3967e+01, -6.2849e+01),
    3: (6.5977, -6.6046e-02, -3.4297e-01, 1.6795e+00, -1.4411e+01, 4.7156e+01, -8.3837e+01, 5.4591e+01),
    4: (66.292, -4.6386e-01, 2.2484e-01, -7.0369e+00, 3.7612e+01, -1.3644e+02, 2.7679e+02, -2.1696e+02),
    5: (-15880.0, -1.9137e-01, -4.8321e-01, 3.1836e+00, -1.502e+01, 3.8493e+01, -4.6973e+01, 2.5774e+01),
    6: (-1.9213, 1.0384e-01, -9.5723e-01, 6.8998e+00, -2.0852e+01, 3.3866e+01, -2.872e+01, 9.8202e+00),
    7: (-0.73864, -2.2055e-01, 1.4369e+00, -4.4031e+00, 1.0249e+01, -1.2116e+01, 6.7657e+00, -1.4508e+00),
    8: (-23.454, -7.5081e-01, 9.4582e-01, -7.3063e-01, 3.6148e-01, -1.0659e-01, 1.6802e-02, -1.0874e-03),
    9: (-5.8923, -3.9019e-01, 4.0378e-01, -2.8941e-01, 1.3162e-01, -3.6797e-02, 5.5488e-03, -3.3021e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11454784B2/embodiment-2")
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
