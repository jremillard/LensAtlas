"""US10768396B2/example-3: wide-angle lens, 14 elements, 7.14 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 7.14 / 2.88
HALF_FIELD = 57.355

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.534, 2.7, (1.883, 40.8)),  # 1
    (22.807, 4.64, None),
    (27.509, 2.5, (1.883, 40.8)),
    (18.423, 3.24, None),
    (22.194, 2.5, (1.8061, 40.88)),  # 5
    (12.308, 11.39, None),
    (-52.674, 1.7, (1.437, 95.1)),
    (28.15, 4.17, (1.8061, 33.27)),
    (176.442, 28.14, None),
    (15.571, 4.0, (1.8061, 40.88)),  # 10
    (20.314, 6.89, None),
    (INF, 1.25, None),  # 12: stop
    (37.996, 0.75, (1.673, 38.15)),
    (25.377, 2.82, (1.497, 81.54)),
    (-21.144, 2.93, None),  # 15
    (-12.171, 0.8, (1.51633, 64.14)),
    (12.171, 3.09, (1.497, 81.54)),
    (-2449.791, 0.15, None),
    (22.985, 4.06, (1.437, 95.1)),
    (-17.837, 0.15, None),  # 20
    (42.216, 3.0, (1.497, 81.61)),
    (-22.203, 1.0, None),
    (-222.327, 0.8, (1.90366, 31.32)),
    (17.758, 1.66, None),
    (33.753, 3.81, (1.51633, 64.06)),  # 25
    (-38.501, 14.74, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 5.37803e-05, -3.98313e-07, 1.09495e-09, -1.05283e-12, 0.0),
    6: (-0.478, 4.93152e-05, -5.07624e-07, -1.02107e-09, 1.42456e-11, -3.67902e-14),
    10: (0.0, 4.49075e-05, 3.50017e-07, -1.81083e-10, 3.28059e-11, 0.0),
    11: (2.202, 6.05422e-05, 8.77251e-07, -9.79817e-09, 1.99367e-10, 0.0),
    21: (0.0, -5.69423e-05, 7.115e-08, -6.67964e-09, 1.999e-11, 0.0),
    22: (0.0, 2.96556e-05, 1.3588e-07, -6.35669e-09, 3.90872e-11, 0.0),
    25: (0.0, 1.36963e-05, -1.93487e-07, 3.03819e-10, 0.0, 0.0),
    26: (0.0, 4.17364e-05, -3.01793e-07, 1.61491e-09, -1.53276e-11, 5.82244e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10768396B2/example-3")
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
