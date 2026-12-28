"""US12360344B2/table-11: wide-angle lens, 7 elements, 5.801 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.801 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 53.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.3056, 2.0, (1.77, 49.61)),  # 1
    (7.1466, 7.0799, None),
    (-6.4883, 5.0, (1.59, 61.16)),
    (-8.0322, 5.2905, None),
    (12.7549, 2.7799, (1.62, 63.41)),  # 5
    (-119.8258, 4.3579, None),
    (INF, 1.1074, None),  # 7: stop
    (12.3068, 2.0953, (1.59, 61.16)),
    (-40.3547, 1.1414, None),
    (-46.1894, 1.2, (1.76, 27.55)),  # 10
    (5.7421, 3.1066, (1.57, 56.06)),
    (-21.4927, 1.5, None),
    (63.2651, 5.1696, (1.59, 61.16)),
    (67.88, 0.3259, None),
    (INF, 1.046, (1.52, 64.21)),  # 15
    (INF, 1.5233, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.208, 3e-04, 3.16e-06, 3.65e-09, 2.2e-09, -2.93e-11, 3.31e-13),
    4: (-0.194, 1.63e-04, 2.36e-06, -3.52e-08, 1.53e-09, -2.58e-11, 1.42e-13),
    8: (-6.24, 4.16e-04, -3.03e-05, 1.06e-06, -9.27e-08, 2e-10, 2.67e-13),
    9: (32.9, 7.55e-05, -2.23e-05, -1.31e-07, -4.52e-08, 3.6e-10, -2.62e-12),
    13: (-110.0, -6.72e-04, -3.82e-05, 6.16e-07, -7.82e-08, 6.24e-10, 1.33e-12),
    14: (98.5, -9.07e-04, -3.36e-05, 3.26e-07, 1.14e-08, -1.89e-10, 5.37e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12360344B2/table-11")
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
