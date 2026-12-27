"""US11966016B2/embodiment-3: wide-angle lens, 6 elements, 1.95 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.95 / 2.4
HALF_FIELD = 59.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.785, None),  # 1: stop
    (-6.397, 0.231, (1.5444, 55.82)),
    (3.243, 0.532, None),
    (2.593, 0.735, (1.5444, 55.82)),
    (-0.969, 0.02, None),  # 5
    (4.824, 0.222, (1.64, 23.54)),
    (1.597, 0.248, None),
    (-3.005, 0.58, (1.5444, 55.82)),
    (-1.539, 0.183, None),
    (-13.353, 0.528, (1.5444, 55.82)),  # 10
    (-1.448, 0.16, None),
    (4.002, 0.343, (1.64, 23.54)),
    (0.785, 0.312, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.214, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (32.174, 6.6868e-01, -1.0124e+00, 1.4857e+00, -1.6382e+00, 1.0173e+00, -3.2758e-01, 5.3445e-02),
    3: (-16.683, 9.6979e-01, -6.7138e-01, -5.2473e-01, 8.8075e+00, -2.2604e+01, 1.8569e+01, -2.4306e+00),
    4: (-6.0619, 5.1724e-02, 4.3723e-01, -1.34e+01, 1.2977e+02, -7.4409e+02, 2.2131e+03, -2.7206e+03),
    5: (-10.78, -1.296e+00, 4.852e+00, -1.7576e+01, 3.4919e+01, -3.2692e+01, -1.3304e+00, 1.4893e+01),
    6: (34.898, -4.899e-01, -6.3153e-01, 7.2008e+00, -3.9906e+01, 1.0434e+02, -1.3859e+02, 7.8437e+01),
    7: (-17.037, 9.2637e-02, -1.449e+00, 6.621e+00, -1.9062e+01, 3.2075e+01, -2.9286e+01, 1.1432e+01),
    8: (7.4282, 4.4623e-01, -1.0299e+00, 1.7587e+00, 1.7615e-01, -4.4777e+00, 5.5175e+00, -2.2469e+00),
    9: (-4.3594, 4.1686e-01, -2.2976e+00, 5.1781e+00, -7.7536e+00, 7.8029e+00, -4.3349e+00, 9.5482e-01),
    10: (83.434, 7.6855e-01, -2.7459e+00, 5.1048e+00, -6.6101e+00, 5.4552e+00, -2.492e+00, 4.7242e-01),
    11: (-1.3579, 1.0908e+00, -2.9763e+00, 4.7191e+00, -4.668e+00, 2.7469e+00, -8.8064e-01, 1.1833e-01),
    12: (-0.15542, 1.8957e-02, -1.9885e+00, 3.9478e+00, -3.7996e+00, 1.9282e+00, -4.8546e-01, 4.7067e-02),
    13: (-1.9471, -6.5074e-01, 6.7055e-01, -4.3222e-01, 1.7661e-01, -4.467e-02, 6.2982e-03, -3.7334e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11966016B2/embodiment-3")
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
