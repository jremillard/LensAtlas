"""US11493738B2/embodiment-2: miniature camera lens, 5 elements, 3.27 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.27 / 2
HALF_FIELD = 39.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.175, None),  # 1: stop
    (1.472, 0.483, (1.5444, 55.82)),
    (30.655, 0.085, None),
    (-21.003, 0.23, (1.661, 20.53)),
    (5.916, 0.261, None),  # 5
    (5.973, 0.25, (1.6153, 25.94)),
    (3.835, 0.255, None),
    (-3.606, 0.633, (1.5444, 55.82)),
    (-1.21, 0.431, None),
    (2.812, 0.512, (1.5346, 55.69)),  # 10
    (0.997, 0.419, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.482, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-19.11, 6.7543e-01, -2.0293e+00, 4.8417e+00, -7.0267e+00, -1.6131e-01, 2.355e+01, -4.8881e+01, 4.517e+01, -1.6489e+01),
    3: (-13831.0, -7.1596e-02, -2.112e-01, 1.5887e+00, -4.8844e+00, 2.8613e+00, 1.987e+01, -5.8851e+01, 6.7127e+01, -2.8527e+01),
    4: (125.57, -6.0781e-02, 6.0444e-01, -7.6245e-01, 7.6024e-01, -3.8917e+00, 1.5453e+01, -3.2891e+01, 3.6777e+01, -1.6852e+01),
    5: (-189.44, 8.1031e-02, 1.8492e-01, 1.7536e-01, 5.5568e+00, -5.2516e+01, 2.0045e+02, -4.0055e+02, 4.1395e+02, -1.7538e+02),
    6: (-25.033, -3.2165e-01, -1.0173e+00, 7.5799e+00, -2.7968e+01, 5.7784e+01, -5.3179e+01, -1.3854e+01, 6.8108e+01, -3.9915e+01),
    7: (-147.39, 2.0312e-02, -1.2467e+00, 4.2348e+00, -8.2998e+00, 8.0496e+00, 2.0742e+00, -1.325e+01, 1.1965e+01, -3.6414e+00),
    8: (2.986, -4.6347e-02, 8.6229e-02, -5.5891e-01, 1.2321e+00, -1.7932e+00, 2.642e+00, -2.702e+00, 1.3701e+00, -2.5394e-01),
    9: (-2.3355, -2.3048e-01, 4.6303e-01, -9.5366e-01, 1.2358e+00, -8.8069e-01, 1.8693e-01, 2.5622e-01, -2.2123e-01, 5.3016e-02),
    10: (-83.188, -2.9044e-01, 2.0264e-01, -8.7498e-02, 2.3422e-02, -2.4965e-03, -5.1496e-04, 1.9887e-04, -2.1385e-05, 6.8742e-07),
    11: (-6.0988, -1.3985e-01, 8.894e-02, -4.1072e-02, 1.2429e-02, -2.3295e-03, 2.2028e-04, 6.198e-07, -2.0295e-06, 1.2669e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11493738B2/embodiment-2")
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
