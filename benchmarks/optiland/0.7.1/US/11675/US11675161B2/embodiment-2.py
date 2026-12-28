"""US11675161B2/embodiment-2: telephoto lens, 5 elements, 30 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 30 / 3
HALF_FIELD = 5.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (9.313, 4.6, (1.544, 56.04)),
    (32.182, 4.5, None),
    (46.511, 2.6, (1.5233, 54.52)),
    (-9.261, 0.0, None),  # 5
    (-9.261, 2.45, (1.6614, 20.41)),
    (-45.505, 1.282, None),
    (-556.818, 2.62, (1.5345, 57.09)),
    (5.99, 3.0, None),
    (10.536, 2.65, (1.6614, 20.41)),  # 10
    (32.515, 6.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.26905, 1.239e-04, -4.0793e-07, 7.4101e-08, -1.9388e-09, -1.9e-11, 1.7144e-12, 4.4697e-14, -1.5457e-15, -3.7416e-18),
    3: (39.576, 2.0479e-04, -6.0027e-06, -2.7745e-07, 5.5842e-09, 2.3857e-10, -1.3157e-11, -2.6315e-13, 3.9615e-14, -1.6547e-15),
    4: (-156.84, 9.8465e-04, -6.2264e-05, -3.1369e-07, 3.3323e-08, 1.2097e-08, 3.0786e-10, -5.0803e-11, -3.6917e-12, 2.3018e-13),
    5: (2.9866, -3.0438e-03, 6.2632e-04, -2.185e-05, -1.3201e-06, -8.0429e-09, 5.0337e-09, 3.3863e-10, 4.9472e-12, -1.8249e-12),
    6: (2.9866, -3.0438e-03, 6.2632e-04, -2.185e-05, -1.3201e-06, -8.0429e-09, 5.0337e-09, 3.3863e-10, 4.9472e-12, -1.8249e-12),
    7: (1.6685, 1.9221e-04, 8.1303e-05, -4.2937e-06, -4.7984e-07, 1.8992e-08, 2.0577e-09, 1.013e-10, -9.4264e-12, -3.9022e-13),
    8: (-200.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-0.91828, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-2.2992, -6.3397e-05, -2.0417e-05, -1.2604e-06, 1.2936e-08, 2.482e-09, -3.382e-09, 1.3125e-10, 6.3024e-11, -4.7171e-12),
    11: (-97.64, -1.9434e-04, -4.1291e-05, -2.2508e-08, 3.2923e-08, -4.445e-08, 2.6283e-09, 5.3619e-10, -4.5544e-11, 1.9462e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11675161B2/embodiment-2")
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
