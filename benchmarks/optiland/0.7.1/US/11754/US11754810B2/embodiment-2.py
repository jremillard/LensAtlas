"""US11754810B2/embodiment-2: miniature camera lens, 7 elements, 6.146 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.146 / 1.8
HALF_FIELD = 41.855

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.777, None),  # 1: stop
    (2.204, 0.982, (1.497, 81.6)),
    (6.142, 0.251, None),
    (9.096, 0.32, (1.68, 18.14)),
    (6.32, 0.248, None),  # 5
    (10.72, 0.35, (1.5444, 55.82)),
    (48.335, 0.34, None),
    (611254711.0, 0.375, (1.67, 19.39)),
    (16.015, 0.504, None),
    (-17.185, 0.59, (1.5661, 37.71)),  # 10
    (-12.649, 0.296, None),
    (2.823, 0.58, (1.5346, 55.69)),
    (8.04, 0.77, None),
    (-4.154, 0.5, (1.5346, 55.69)),
    (5.367, 0.188, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.582, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.21615, 3.0152e-03, 1.1606e-04, 9.231e-04, -5.9943e-04, 1.5309e-04, 9.9193e-05, -9.7079e-05, 3.1398e-05, -4.0047e-06),
    3: (-26.271, 9.9428e-03, -2.9256e-03, -2.6115e-04, 9.1517e-04, -5.9601e-04, 5.537e-05, 8.7215e-05, -3.6659e-05, 4.2333e-06),
    4: (27.633, -2.0637e-02, 5.5133e-03, -1.1443e-03, 6.785e-04, 1.5748e-04, -3.7481e-04, 2.2583e-04, -5.2615e-05, 3.5529e-06),
    5: (-34.889, 2.7427e-03, 4.3244e-04, 1.8931e-03, -1.8957e-03, 5.5642e-03, -6.8426e-03, 4.5734e-03, -1.5713e-03, 2.2968e-04),
    6: (-99.9, -7.3403e-03, -6.0271e-03, -5.8266e-03, 6.1727e-03, -5.0991e-03, 2.6173e-03, -8.6721e-04, 2.2302e-04, -2.7757e-05),
    7: (-99.99, -1.8461e-02, -8.975e-03, 2.3132e-02, -5.3287e-02, 6.4341e-02, -4.699e-02, 2.0487e-02, -4.8457e-03, 4.7671e-04),
    8: (99.76, -5.6335e-02, 1.1453e-02, -3.0017e-02, 5.1953e-02, -5.9123e-02, 4.1875e-02, -1.8078e-02, 4.393e-03, -4.6278e-04),
    9: (-88.715, -4.1043e-02, 3.6217e-03, -1.1353e-03, -9.5565e-04, 1.6116e-03, -1.0873e-03, 4.1514e-04, -8.4323e-05, 7.0608e-06),
    10: (-99.99, -2.0138e-02, 2.2223e-03, -1.0577e-03, -2.2226e-03, 2.065e-03, -1.0347e-03, 3.1933e-04, -5.4616e-05, 3.8861e-06),
    11: (-74.654, -7.9998e-02, 3.4089e-02, -1.5548e-02, 6.3061e-03, -2.221e-03, 5.6413e-04, -8.58e-05, 6.8396e-06, -2.2008e-07),
    12: (-9.9204, 5.1133e-04, -1.5413e-02, 4.2537e-03, -9.784e-04, 1.8441e-04, -2.1404e-05, 1.3822e-06, -4.5104e-08, 5.6222e-10),
    13: (2.7834, 3.2962e-02, -2.7045e-02, 7.6668e-03, -1.3889e-03, 1.7064e-04, -1.3631e-05, 6.4951e-07, -1.5899e-08, 1.3868e-10),
    14: (-0.52133, -3.352e-02, 1.2774e-02, -2.0735e-03, 2.2523e-04, -1.823e-05, 1.0745e-06, -4.2197e-08, 9.6564e-10, -9.6427e-12),
    15: (-37.127, -2.5755e-02, 5.4879e-03, -9.1256e-04, 1.1699e-04, -1.0756e-05, 6.5792e-07, -2.506e-08, 5.3578e-10, -4.904e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11754810B2/embodiment-2")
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
