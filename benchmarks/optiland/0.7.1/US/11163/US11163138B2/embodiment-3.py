"""US11163138B2/embodiment-3: miniature camera lens, 6 elements, 3.489 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.489 / 2.2
HALF_FIELD = 40.185

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.682, 0.215, (1.6713, 19.24)),
    (1.28, 0.051, None),
    (1.467, 0.501, (1.5445, 55.99)),
    (8.605, 0.149, None),  # 5
    (2.358, 0.277, (1.497, 81.55)),
    (3.201, 0.338, None),
    (-3.593, 0.345, (1.883, 40.77)),
    (-2.385, 0.378, None),
    (-0.761, 0.25, (1.6613, 20.37)),  # 10
    (-1.133, 0.035, None),
    (1.472, 0.997, (1.5352, 56.09)),
    (1.45, 0.793, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.63023, -1.0796e-01, 5.0079e-02, -8.3537e-02, -1.3649e-02, 2.9669e-02, 9.2694e-02, -9.537e-02),
    3: (-2.5307, -1.1565e-01, 2.0439e-01, -1.6266e-01, -3.4269e-01, 2.6549e-01, 6.3112e-01, -5.9363e-01),
    4: (0.93814, -2.0067e-01, 2.0036e-01, -2.3206e-01, -1.4117e-01, 1.3599e-01, 1.917e-01, -1.6167e-01),
    5: (-0.035, -1.4297e-01, 1.2235e-02, 7.9564e-03, 2.1205e-02, -6.3443e-02, -6.8251e-02, 1.5399e-01),
    6: (-4.8663, -2.0065e-01, 4.243e-03, -8.1157e-02, 1.2032e-01, 3.1605e-02, -1.3603e-01, 8.943e-02),
    7: (0.24358, -8.4122e-02, -1.0231e-01, 4.4017e-03, 7.2199e-02, -1.6464e-02, -6.0169e-02, 5.0925e-02),
    8: (0.0, -1.4701e-01, 1.6323e-02, -4.3327e-02, -1.7764e-02, 5.0235e-02, 7.1336e-02, -5.1226e-02),
    9: (2.9567, -9.6393e-02, 2.5934e-02, 1.2612e-02, -1.1264e-02, 1.8071e-02, 1.0563e-02, 2.3332e-03),
    10: (-4.666, -5.3315e-02, -1.7623e-02, -1.5046e-02, 1.1314e-02, -3.3457e-04, -4.7026e-03, -9.4773e-04),
    11: (-4.9069, 1.2261e-02, -1.4954e-02, 1.6874e-03, 1.5334e-03, 4.2435e-04, 4.1623e-04, -1.4636e-04),
    12: (-0.12791, -1.0593e-01, 1.7405e-02, 1.6657e-04, -3.042e-03, -3.8464e-06, -1.0149e-05, 1.4935e-06),
    13: (-6.1942, -4.643e-02, 9.5723e-03, -1.679e-03, 1.2365e-04, -2.0057e-06, -4.7513e-07, 2.1765e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11163138B2/embodiment-3")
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
