"""US11914221B2/table-1: miniature camera lens, 5 elements, 3.396 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.396 / 2.03
HALF_FIELD = 39.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.297, None),  # 1: stop
    (1.218, 0.541, (1.5444, 55.82)),
    (5.651, 0.079, None),
    (28.003, 0.23, (1.661, 20.53)),
    (3.71, 0.287, None),  # 5
    (12.398, 0.26, (1.661, 20.53)),
    (10.997, 0.455, None),
    (-30.924, 0.555, (1.5346, 55.69)),
    (-1.245, 0.299, None),
    (-4.091, 0.299, (1.5346, 55.69)),  # 10
    (1.367, 0.324, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.17394, -7.9282e-02, 9.1224e-01, -7.267e+00, 3.4339e+01, -1.0273e+02, 1.9486e+02, -2.2732e+02, 1.4856e+02, -4.1733e+01),
    3: (0.57525, -1.5979e-01, 6.9004e-01, -6.2876e+00, 3.8601e+01, -1.3765e+02, 2.9258e+02, -3.6759e+02, 2.5032e+02, -7.0586e+01),
    4: (-445.94, -1.5083e-01, 4.9319e-01, -7.1813e-01, 5.2452e+00, -2.5828e+01, 6.7308e+01, -9.9385e+01, 7.828e+01, -2.513e+01),
    5: (19.137, -8.8365e-02, 1.6803e-01, 2.5266e+00, -1.5572e+01, 5.4127e+01, -1.1756e+02, 1.5333e+02, -1.0746e+02, 3.074e+01),
    6: (148.56, -3.1804e-01, -9.8868e-02, 2.7055e-01, -5.3787e-01, 9.5345e+00, -5.1219e+01, 1.181e+02, -1.2555e+02, 5.0055e+01),
    7: (73.17, -1.9568e-01, -6.7419e-01, 3.9313e+00, -1.3356e+01, 2.9655e+01, -4.2847e+01, 3.9223e+01, -2.0556e+01, 4.6572e+00),
    8: (221.21, 7.3745e-02, -3.2505e-01, 4.9286e-01, -4.5322e-01, 2.2744e-01, -5.2207e-02, 7.6202e-04, 1.7572e-03, -2.1925e-04),
    9: (-1.2076, 2.8008e-01, -4.1597e-01, 2.6304e-01, 2.0292e-01, -4.118e-01, 2.6605e-01, -8.7292e-02, 1.4695e-02, -1.0082e-03),
    10: (-7.4069, -1.7169e-01, -1.9499e-01, 4.8369e-01, -3.7199e-01, 1.5422e-01, -3.8277e-02, 5.7044e-03, -4.7178e-04, 1.6655e-05),
    11: (-7.8475, -2.1786e-01, 1.5509e-01, -7.6352e-02, 2.5941e-02, -6.1259e-03, 9.6114e-04, -9.301e-05, 4.9702e-06, -1.1179e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11914221B2/table-1")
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
