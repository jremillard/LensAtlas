"""US10495852B2/embodiment-2: miniature camera lens, 6 elements, 4.056 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.056 / 2.2
HALF_FIELD = 43.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (2.043, 0.45, (1.5449, 55.93)),
    (6.663, 0.039, None),
    (5.261, 0.215, (1.6613, 20.37)),
    (4.357, 0.538, None),  # 5
    (-4.849, 0.21, (1.6713, 19.24)),
    (398.332, 0.053, None),
    (3.885, 0.32, (1.755, 52.32)),
    (10.634, 0.682, None),
    (21.217, 0.613, (1.7292, 54.68)),  # 10
    (-2.967, 1.039, None),
    (-2.058, 0.21, (1.5352, 56.09)),
    (6.688, 0.123, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.17137, -4.9031e-03, -2.0444e-02, -3.4108e-03, -8.9752e-03, -1.9556e-02, 1.7978e-02, -6.4356e-03),
    3: (-15.027, -8.2814e-02, 5.5841e-03, 1.5037e-02, -1.3307e-02, -5.5629e-03, -3.1767e-03, 2.3608e-04),
    4: (-26.374, -2.6884e-02, 3.9877e-02, 3.0807e-02, 2.2935e-03, -9.0656e-03, -4.1802e-03, 9.5011e-04),
    5: (0.79727, 1.2404e-02, 2.4641e-02, 1.0204e-02, 1.125e-03, 3.4269e-03, 1.0257e-03, -3.5814e-03),
    6: (10.957, -3.8839e-02, -3.9124e-02, 5.712e-03, 1.4883e-02, -1.3183e-02, -1.4331e-02, 1.8811e-02),
    7: (0.0, -8.7813e-02, 1.1588e-02, 1.0053e-02, -1.3579e-02, 6.9696e-03, -3.083e-03, 1.7513e-03),
    8: (0.078796, -9.4758e-02, 4.41e-02, -4.6484e-03, -9.9368e-04, 4.1556e-04, 1.5897e-04, -8.9448e-05),
    9: (-2.529, -5.0327e-02, 8.8531e-03, 8.799e-04, 2.9612e-03, -5.3459e-04, 7.7888e-05, -6.3844e-05),
    10: (4.7341, -1.0017e-02, 5.6535e-03, -2.997e-03, 3.8365e-04, 1.3581e-05, 1.6919e-06, -8.8299e-07),
    11: (-0.23137, 1.4669e-02, 5.2836e-03, -1.8466e-03, 2.5473e-04, -6.655e-06, -9.1624e-07, 1.3874e-08),
    12: (-2.4326, -4.4425e-02, 7.5686e-03, 1.2463e-04, -6.2064e-05, -5.277e-06, 1.3524e-06, -5.5943e-08),
    13: (3.3943, -3.7383e-02, 4.0346e-03, -2.0783e-04, 5.8331e-06, -5.1607e-06, 7.8961e-07, -3.8005e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10495852B2/embodiment-2")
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
