"""US11366291B2/embodiment-6: miniature camera lens, 3 elements, 2.16 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.16 / 2.44
HALF_FIELD = 35.74

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.042, None),  # 1: stop
    (1.029, 0.569, (1.5397, 55.85)),
    (-13.85, 0.318, None),
    (-0.606, 0.15, (1.686, 31.05)),
    (-1.252, 0.308, None),  # 5
    (0.997, 0.818, (1.6634, 53.17)),
    (1.605, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.58043, 1.8396e-01, -1.7481e+01, 4.8475e+02, -8.1761e+03, 8.5502e+04, -5.6129e+05, 2.2485e+06, -5.0211e+06, 4.7855e+06),
    3: (87.483, -7.397e-01, 1.7548e+00, -5.1417e+01, 5.131e+02, -2.6722e+03, 4.8903e+03, 1.7066e+04, -9.7073e+04, 1.3185e+05),
    4: (0.078665, -1.8913e+00, -3.0111e+01, 1.1063e+03, -1.6517e+04, 1.537e+05, -8.9186e+05, 3.1269e+06, -6.0761e+06, 5.0381e+06),
    5: (1.4949, -1.9798e+00, -2.1215e+01, 6.7773e+02, -7.9997e+03, 5.6382e+04, -2.4502e+05, 6.437e+05, -9.4049e+05, 5.8812e+05),
    6: (-9.7389, -2.2267e-01, -9.3801e-02, 1.6564e+00, -3.9078e+00, 4.8465e+00, -3.6015e+00, 1.6105e+00, -4.0003e-01, 4.2398e-02),
    7: (-1.6515, -2.7938e-01, -1.0503e-01, 7.8603e-01, -1.2014e+00, 1.0283e+00, -5.4849e-01, 1.7992e-01, -3.306e-02, 2.5911e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11366291B2/embodiment-6")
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
