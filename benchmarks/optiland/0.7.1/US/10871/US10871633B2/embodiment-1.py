"""US10871633B2/embodiment-1: miniature camera lens, 6 elements, 3.414 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.414 / 2
HALF_FIELD = 40.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.595, 0.21, (1.661, 20.373)),
    (1.225, 0.122, None),
    (1.972, 0.322, (1.72, 43.69)),
    (4.373, 0.103, None),  # 5
    (2.345, 0.422, (1.497, 81.546)),
    (12.082, 0.402, None),
    (-5.922, 0.441, (1.535, 56.093)),
    (-2.453, 0.334, None),
    (-0.729, 0.243, (1.661, 20.373)),  # 10
    (-1.031, 0.03, None),
    (1.508, 0.946, (1.535, 56.093)),
    (1.43, 0.813, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4063, -1.3074e-01, 1.3636e-01, -1.6499e-01, -4.6734e-03, 1.2358e-01, 7.4173e-02, -1.3209e-01),
    3: (-2.1437, -1.3058e-01, 2.1536e-01, -1.1404e-01, -3.0048e-01, 1.6991e-01, 5.3604e-01, -5.3829e-01),
    4: (2.1011, -1.4843e-01, 1.7113e-01, -1.2784e-01, -8.4905e-02, 1.2608e-02, 2.2936e-02, -5.898e-02),
    5: (-133.36, 2.8587e-03, -1.7554e-02, 9.3339e-02, 4.9184e-02, -2.1931e-01, -2.2086e-01, 3.5478e-01),
    6: (-0.59957, -1.6148e-01, 2.2457e-01, -1.4049e-01, -1.9234e-02, -3.0309e-02, 1.8653e-02, 4.3156e-02),
    7: (-22.146, -9.1029e-02, -4.4823e-02, -1.6062e-02, -2.0792e-02, -2.0517e-02, 1.5423e-02, 6.5363e-03),
    8: (32.03, -1.336e-01, -4.4366e-02, -2.123e-02, -2.7262e-02, 7.2748e-02, 9.4948e-02, -7.5476e-02),
    9: (2.2642, -8.7188e-02, 9.6502e-03, 1.8576e-03, 2.6078e-03, 3.6045e-02, 2.7573e-02, -3.1518e-02),
    10: (-3.7807, -5.682e-02, -6.3485e-03, -7.8016e-03, 1.3568e-02, 7.016e-03, -5.1233e-03, -4.3899e-03),
    11: (-3.3682, -8.3812e-03, -1.2228e-02, 5.0426e-03, 1.436e-03, 5.1351e-04, 6.1706e-04, -1.1592e-05),
    12: (-12.2, -1.2115e-01, 1.7069e-02, 1.3554e-03, 1.169e-04, -3.0078e-05, -2.194e-05, 2.6407e-06),
    13: (-4.9069, -5.6762e-02, 1.3519e-02, -2.3056e-03, 1.4871e-04, 2.6983e-06, -6.3865e-07, -2.1391e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10871633B2/embodiment-1")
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
