"""US10712534B2/embodiment-3: wide-angle lens, 6 elements, 3.898 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.898 / 2.2
HALF_FIELD = 45.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (2.283, 0.408, (1.5352, 56.09)),
    (8.503, 0.037, None),
    (4.315, 0.215, (1.6713, 19.24)),
    (3.611, 0.402, None),  # 5
    (-5.001, 0.221, (1.6713, 19.24)),
    (-33.938, 0.047, None),
    (10.019, 0.526, (1.7292, 54.68)),
    (-8.331, 0.814, None),
    (7.504, 0.712, (1.5352, 56.09)),  # 10
    (-1.95, 0.779, None),
    (-1.939, 0.23, (1.8208, 42.71)),
    (6.853, 0.111, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.042393, 9.668e-04, 1.3014e-03, -5.1477e-03, 5.5126e-03, -6.9194e-03, -2.312e-03, 6.3683e-03),
    3: (23.355, -2.4397e-02, -6.686e-03, 2.0914e-02, -8.5547e-03, -4.3896e-03, 1.9154e-03, 9.0745e-03),
    4: (-14.221, -1.9422e-02, -1.2206e-02, 1.357e-02, 1.344e-02, 3.8344e-03, -4.1691e-04, -2.9122e-03),
    5: (2.3868, -4.5252e-02, -2.2734e-02, 5.4489e-03, 6.6341e-04, 8.3633e-03, 2.074e-03, -3.7985e-03),
    6: (17.1, -1.0262e-02, -4.9791e-02, 8.1095e-03, -3.1128e-03, -7.4093e-03, 1.8859e-03, 1.09e-02),
    7: (459.12, -4.7806e-02, 2.758e-02, 1.7156e-02, -1.1553e-02, 3.4801e-03, -4.3014e-03, 1.7907e-03),
    8: (22.874, -1.054e-01, 5.6177e-02, -3.396e-03, -3.0353e-03, 1.5473e-04, -1.2293e-04, 1.7386e-04),
    9: (2.9568, -6.9104e-02, 3.8495e-03, -3.3338e-03, 2.4235e-03, -7.4057e-04, 4.1293e-05, 2.7562e-04),
    10: (-0.96878, -3.3616e-02, 1.2369e-02, -4.2239e-03, 3.8559e-04, -4.0252e-05, 8.4998e-06, 1.6511e-07),
    11: (-0.59637, 3.5059e-02, 6.2863e-03, -1.8551e-03, 1.8951e-04, -7.0416e-06, 8.6416e-08, -4.1185e-08),
    12: (-3.8236, -2.9702e-02, 5.3445e-03, 8.4197e-05, -5.5656e-05, -5.2757e-06, 1.3604e-06, -7.3347e-08),
    13: (3.7329, -3.8006e-02, 4.9052e-03, -3.4422e-04, -3.9169e-06, -1.8064e-06, 5.6096e-07, -3.3736e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10712534B2/embodiment-3")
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
