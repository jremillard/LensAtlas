"""US12228702B2/example-1: miniature camera lens, 7 elements, 6.69 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.69 / 1.95
HALF_FIELD = 42.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4469, None),  # 1: stop
    (2.6058, 0.5426, (1.535, 55.69)),
    (4.4454, 0.1976, None),
    (4.2354, 0.689, (1.535, 55.69)),
    (24.937, 0.05, None),  # 5
    (15.0229, 0.3, (1.671, 19.24)),
    (5.7129, 0.4853, None),
    (INF, 0.4239, (1.671, 19.24)),
    (INF, 0.6575, None),
    (18.5698, 0.52, (1.535, 55.69)),  # 10
    (-66.4145, 0.5419, None),
    (3.8326, 0.55, (1.671, 19.24)),
    (3.765, 0.723, None),
    (35.6586, 0.6892, (1.535, 55.69)),
    (3.4689, 0.4, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5201, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.79718, -1.477304e-02, 6.310304e-02, -1.193991e-01, 1.325188e-01, -9.226317e-02, 4.028446e-02, -1.069355e-02, 1.576802e-03, -9.921308e-05),
    3: (-17.54387, 2.979555e-03, 8.616503e-03, -3.038989e-02, 4.43291e-02, -3.686253e-02, 1.86125e-02, -5.51808e-03, 8.719524e-04, -5.66885e-05),
    4: (-1.376783, -3.350337e-02, 9.091011e-02, -1.881465e-01, 2.509227e-01, -2.086369e-01, 1.096955e-01, -3.539098e-02, 6.408408e-03, -5.012896e-04),
    5: (0.0, -8.315653e-02, 1.17447e-01, -9.734332e-02, 2.6474e-02, 2.988617e-02, -3.618064e-02, 1.759073e-02, -4.208714e-03, 4.006308e-04),
    6: (0.0, -5.763141e-02, 8.969886e-02, -3.496699e-02, -5.726829e-02, 9.638554e-02, -6.91341e-02, 2.783676e-02, -6.09868e-03, 5.634313e-04),
    7: (8.217727, -2.726318e-02, 1.001072e-01, -1.711838e-01, 1.901255e-01, -1.327241e-01, 5.368929e-02, -1.000796e-02, -7.149316e-05, 2.090606e-04),
    8: (-20.11736, -1.271261e-02, -9.348891e-02, 2.234841e-01, -3.150695e-01, 2.791395e-01, -1.563687e-01, 5.356596e-02, -1.018471e-02, 8.186416e-04),
    9: (-3.957558, -3.127025e-02, -9.158736e-03, 2.383111e-02, -3.267458e-02, 2.725614e-02, -1.379152e-02, 4.127497e-03, -6.631858e-04, 4.366859e-05),
    10: (49.49817, 2.280018e-02, -4.3798e-02, 3.638715e-02, -2.032879e-02, 7.046699e-03, -1.517496e-03, 1.97603e-04, -1.419008e-05, 4.301586e-07),
    11: (-15.7185, 2.370249e-02, -3.769018e-02, 2.7268e-02, -1.219693e-02, 3.32812e-03, -5.557174e-04, 5.563538e-05, -3.076089e-06, 7.236326e-08),
    12: (0.0, -1.148511e-02, -1.927176e-02, 7.417869e-03, -1.43867e-03, 1.14314e-04, 3.415916e-06, -1.167047e-06, 6.814305e-08, -1.251775e-09),
    13: (0.0, -1.349904e-02, -1.58065e-02, 6.639494e-03, -1.61618e-03, 2.546766e-04, -2.590541e-05, 1.625391e-06, -5.655775e-08, 8.25134e-10),
    14: (44.93056, -7.439322e-02, 1.31174e-02, -8.714856e-04, -1.079155e-05, 5.910517e-06, -4.403866e-07, 1.636313e-08, -3.175609e-10, 2.571453e-12),
    15: (-16.79157, -3.321396e-02, 2.053146e-03, 8.990798e-04, -2.235566e-04, 2.393066e-05, -1.440038e-06, 5.040712e-08, -9.588362e-10, 7.66772e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12228702B2/example-1")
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
