"""US11314048B2/embodiment-1: miniature camera lens, 7 elements, 4.016 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.016 / 2.2
HALF_FIELD = 35.905

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (2.007, 0.407, (1.5445, 55.99)),
    (4.679, 0.376, None),
    (7.082, 0.221, (1.7174, 29.52)),
    (6.886, 0.366, None),  # 5
    (-2.258, 0.205, (1.6613, 20.37)),
    (-3.504, 0.02, None),
    (4.453, 0.447, (1.713, 53.87)),
    (-32.78, 0.659, None),
    (10.697, 0.28, (1.5445, 55.99)),  # 10
    (15.839, 0.147, None),
    (1.943, 0.262, (1.5445, 55.99)),
    (3.969, 0.557, None),
    (-6.399, 0.259, (1.5352, 56.12)),
    (2.356, 0.585, None),  # 15
    (INF, 0.21, (1.5163, 64.15)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20133, 9.5703e-03, 1.1154e-02, 6.1651e-03, 1.1451e-02, -4.4578e-02, 4.2338e-02, -1.8307e-02),
    3: (4.0007, -1.2444e-03, 1.7522e-02, 2.1255e-02, -5.2476e-02, 2.6553e-02, -4.5442e-02, 1.7563e-02),
    4: (42.639, -9.6908e-02, 3.0683e-02, 2.6268e-02, -1.5872e-01, 2.05e-01, -1.5067e-01, 2.4269e-02),
    5: (-189.3, -4.5496e-02, -7.2287e-02, 2.1635e-01, -4.247e-01, 5.855e-01, -4.3294e-01, 1.7956e-01),
    6: (0.0, -8.027e-02, -7.5542e-02, 1.4797e-01, -5.0133e-02, -2.6691e-02, 8.8919e-02, -1.2081e-03),
    7: (0.0, -8.2439e-02, 5.9617e-02, -2.0616e-02, 6.5875e-02, -1.6807e-01, 1.4533e-01, -3.6237e-02),
    8: (9.9457, -1.0385e-01, 1.4994e-01, -1.554e-01, 9.9168e-02, -5.4044e-02, 2.6034e-02, -5.881e-03),
    9: (0.0, -7.5502e-02, 4.8518e-02, -1.245e-02, -5.0951e-03, 1.4236e-02, -1.2447e-02, 4.6879e-03),
    10: (30.206, -7.6772e-02, 1.5268e-02, -3.1952e-02, 2.5412e-02, -1.0465e-02, 2.8612e-03, -3.5003e-04),
    11: (87.227, -1.7554e-01, 1.0055e-01, -4.1646e-02, 1.1221e-02, -4.9632e-04, -2.0259e-04, -1.6465e-05),
    12: (-2.6675, -8.5429e-02, -7.3461e-02, 5.5833e-02, -3.9918e-03, -1.2247e-02, 5.1183e-03, -6.0571e-04),
    13: (2.8183, 5.4897e-02, -2.2251e-01, 1.8421e-01, -8.4386e-02, 2.1931e-02, -2.983e-03, 1.6225e-04),
    14: (7.3407, -2.5255e-01, 1.5921e-01, -3.8837e-02, 1.671e-03, 1.1919e-03, -2.431e-04, 1.4538e-05),
    15: (-11.3, -1.7223e-01, 1.172e-01, -4.839e-02, 1.2225e-02, -1.8688e-03, 1.5899e-04, -5.8501e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314048B2/embodiment-1")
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
