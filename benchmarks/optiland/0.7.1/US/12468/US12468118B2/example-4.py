"""US12468118B2/example-4: wide-angle lens, 12 elements, 9.315 mm, f/1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 9.315 / 1.77
HALF_FIELD = 49.938

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.1623, 1.5, (1.87071, 40.7)),  # 1
    (10.688, 2.8392, None),
    (21.7452, 2.3, (1.51602, 56.5)),
    (11.3452, 5.5288, None),
    (146.907, 1.0, (1.497, 81.6)),  # 5
    (12.0468, 0.01, (1.56732, 42.8)),
    (12.0468, 4.0, (1.84666, 23.8)),
    (14.3627, 6.8102, None),
    (39.1825, 2.6924, (1.90366, 31.3)),
    (-39.1825, 4.8668, None),  # 10
    (INF, 1.7, None),  # 11: stop
    (33.3168, 0.8, (2.001, 29.1)),
    (10.6436, 0.01, (1.56732, 42.8)),
    (10.6436, 4.4355, (1.55032, 75.5)),
    (-37.8343, 2.5703, None),  # 15
    (21.1788, 4.3302, (1.61881, 63.9)),
    (-18.5674, 1.2015, None),
    (34.0623, 0.8, (1.91082, 35.2)),
    (12.8571, 5.1519, None),
    (168.509, 2.4531, (1.59283, 68.6)),  # 20
    (-28.2574, 10.8, None),
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 3.3448e-04, -2.40675e-06, 1.77608e-08, -7.00153e-11, 0.0, 0.0),
    4: (0.0, 3.78767e-04, -3.23045e-06, 2.23521e-08, -3.15635e-10, 0.0, 0.0),
    16: (0.0, -3.85694e-05, 3.29081e-07, -8.57234e-09, 5.88995e-11, 1.09634e-13, 1.8939e-21),
    17: (0.0, 3.48156e-05, -9.85426e-08, -5.80609e-09, 3.59244e-11, 2.12753e-13, -1.80773e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12468118B2/example-4")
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
