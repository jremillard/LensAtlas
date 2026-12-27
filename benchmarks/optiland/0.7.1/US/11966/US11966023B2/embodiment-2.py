"""US11966023B2/embodiment-2: miniature camera lens, 8 elements, 6.746 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.746 / 2.48
HALF_FIELD = 23.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.714, None),  # 1: stop
    (1.597, 0.994, (1.5439, 55.95)),
    (-5.335, 0.029, None),
    (-10.645, 0.21, (1.67, 19.39)),
    (-6.206, 0.066, None),  # 5
    (-12.192, 0.2, (1.6153, 25.94)),
    (1.58, 0.091, None),
    (14.43, 0.203, (1.67, 19.39)),
    (56.717, 0.35, None),
    (-1283.093, 0.2, (1.5439, 55.95)),  # 10
    (6.363, 0.035, None),
    (-45.464, 0.248, (1.67, 19.39)),
    (-10.497, 1.761, None),
    (-5.216, 0.405, (1.67, 19.39)),
    (-4.354, 0.108, None),  # 15
    (-2.262, 0.523, (1.5439, 55.95)),
    (-3.44, 0.081, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.413, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.1027, -2.3645e-03, -3.4516e-03, 1.0192e-02, -2.3583e-02, 2.9673e-02, -2.2212e-02, 8.6516e-03, -1.2592e-03, -1.2503e-04),
    3: (-98.994, 7.5061e-02, -1.5042e-01, 3.5261e-01, -5.1906e-01, 4.7722e-01, -2.7906e-01, 9.9908e-02, -1.993e-02, 1.693e-03),
    4: (-4.5432, 9.46e-02, -2.1257e-01, 4.8734e-01, -6.2052e-01, 4.6615e-01, -1.7692e-01, 5.123e-03, 2.1308e-02, -5.9834e-03),
    5: (1.0354, 2.686e-01, -4.9812e-01, 6.0841e-01, -1.4538e-01, -6.2418e-01, 9.9676e-01, -7.3462e-01, 2.9743e-01, -5.6343e-02),
    6: (-99.0, 2.0872e-01, -3.0649e-01, -6.5995e-01, 3.5457e+00, -7.0215e+00, 7.9507e+00, -5.3787e+00, 2.0316e+00, -3.2976e-01),
    7: (-9.367, -2.7441e-02, 4.5248e-01, -2.0639e+00, 3.4761e+00, -1.996e+00, -2.1128e+00, 4.4672e+00, -3.0303e+00, 7.7025e-01),
    8: (14.849, 3.5857e-02, 6.142e-01, -1.2499e+00, -1.0045e+00, 9.3218e+00, -1.9919e+01, 2.174e+01, -1.2579e+01, 3.0678e+00),
    9: (88.7, 2.4203e-01, 1.5792e-01, -6.7962e-03, -2.6322e+00, 1.2652e+01, -2.9011e+01, 3.68e+01, -2.5037e+01, 7.1383e+00),
    10: (-99.0, -9.8288e-02, -2.1699e-01, -4.2396e-01, 2.5503e+00, -7.7239e+00, 1.7194e+01, -2.4142e+01, 1.8721e+01, -6.1329e+00),
    11: (-97.18, -9.4249e-02, -8.2143e-02, 2.0216e-05, -4.7269e-01, 2.4123e+00, -4.5494e+00, 4.4953e+00, -2.3254e+00, 4.8477e-01),
    12: (-96.414, -2.1254e-02, 2.4923e-01, -6.5792e-02, -4.2101e-01, 5.8701e-01, -3.0151e-01, 3.3414e-02, 1.9148e-02, -4.1335e-03),
    13: (-99.0, -1.6558e-03, 1.3985e-01, -1.0011e-01, 3.8894e-01, -1.0788e+00, 1.3392e+00, -8.5266e-01, 2.7411e-01, -3.5226e-02),
    14: (1.4512, -4.2943e-02, 4.5203e-02, -7.925e-02, 7.3216e-02, -3.9514e-02, 1.3382e-02, -2.7809e-03, 3.2186e-04, -1.5832e-05),
    15: (1.5808, -2.7919e-02, 1.7408e-03, -1.8976e-02, 2.7495e-02, -1.7974e-02, 6.5885e-03, -1.3721e-03, 1.5124e-04, -6.8602e-06),
    16: (-4.1997, 1.5097e-03, -1.0197e-01, 1.4616e-01, -9.9739e-02, 3.9356e-02, -9.4534e-03, 1.3647e-03, -1.0876e-04, 3.6746e-06),
    17: (-9.94, -1.9539e-02, -4.9121e-02, 7.1913e-02, -4.6599e-02, 1.7598e-02, -4.1664e-03, 6.1371e-04, -5.1736e-05, 1.914e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11966023B2/embodiment-2")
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
