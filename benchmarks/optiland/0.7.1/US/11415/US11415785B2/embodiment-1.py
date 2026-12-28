"""US11415785B2/embodiment-1: wide-angle lens, 14 elements, 12.35 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 12.35 / 2.88
HALF_FIELD = 60.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (160.174, 2.5, (1.58313, 59.4)),  # 1
    (12.313, 3.75, None),
    (19.395, 1.5, (1.497, 81.5)),
    (10.121, 11.53, None),
    (-10.896, 1.45, (1.64, 60.1)),  # 5
    (-9.218, 1.0, (1.80518, 25.4)),
    (-17.732, 0.2, None),
    (167.148, 4.43, (1.76182, 26.5)),
    (-9.61, 1.0, (1.92286, 20.9)),
    (-16.471, 2.45, None),  # 10
    (INF, 2.61, None),  # 11: stop
    (20.673, 3.35, (1.71736, 29.5)),
    (-23.924, 1.2, (1.834, 37.2)),
    (10.052, 6.57, (1.56384, 60.7)),
    (-44.138, 0.15, None),  # 15
    (57.338, 2.02, (1.6935, 50.8)),
    (-811.759, 0.15, None),
    (30.251, 7.15, (1.43875, 94.7)),
    (-14.611, 0.2, None),
    (-26.208, 1.0, (1.91082, 35.3)),  # 20
    (20.621, 7.62, (1.497, 81.5)),
    (-14.416, 0.15, None),
    (-29.485, 1.7, (1.80625, 40.9)),
    (-144.804, 16.54, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-17.0102, 6.59643e-05, -2.74745e-07, 6.80017e-10, -9.63328e-13, 5.97567e-16),
    2: (-0.402034, 2.55727e-05, 4.21826e-07, -3.74213e-09, -1.42096e-11, 5.42009e-14),
    23: (-0.0164175, -1.35194e-04, -5.37724e-07, 1.29614e-08, -1.99767e-10, 9.07686e-13),
    24: (-2916.25, -1.02443e-04, 1.47875e-06, -1.22809e-08, 5.7751e-11, -8.83148e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11415785B2/embodiment-1")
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
