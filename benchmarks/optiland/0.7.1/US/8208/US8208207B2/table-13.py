"""US8208207B2/table-13: miniature camera lens, 6 elements, 4.17 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.17 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (175.353, 0.55, (1.85135, 40.1)),  # 1
    (4.865, 1.677, None),
    (6.482, 1.342, (2.00178, 19.3)),
    (9.735, 14.268, None),
    (INF, 0.0, None),  # 5: stop
    (4.148, 1.783, (1.61881, 63.8)),
    (-48.578, 0.1, None),
    (7.329, 1.511, (1.497, 81.6)),
    (20.199, 0.243, None),
    (-29.483, 1.356, (1.84666, 23.8)),  # 10
    (6.131, 2.111, None),
    (10.034, 1.511, (1.54358, 55.7)),
    (32.048, 1.65, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.51, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.586891, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.287e-03, -2.604e-05, -9.489e-08, 2.626e-09),
    2: (0.0, -3.539e-04, 7.47e-06, 6.516e-06, -3.895e-07),
    3: (0.0, -2.042e-03, -9.88e-05, 7e-06, -1.005e-07),
    4: (0.0, -1.6e-03, -1.173e-04, 8.707e-06, -1.599e-07),
    6: (0.0, 3.148e-04, 1.175e-04, 0.0, 0.0),
    7: (0.0, 2.336e-03, 2.121e-04, -2.756e-05, 0.0),
    10: (0.0, 3.1e-03, -3.532e-04, -1.472e-04, 0.0),
    11: (0.0, 7.141e-03, -2.59e-05, -9.649e-05, 0.0),
    12: (0.0, -3.301e-05, -3.063e-06, 1.229e-07, 0.0),
    13: (0.0, -1.472e-04, -4.845e-06, 2.396e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8208207B2/table-13")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
