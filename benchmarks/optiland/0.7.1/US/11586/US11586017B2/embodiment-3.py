"""US11586017B2/embodiment-3: wide-angle lens, 8 elements, 7.938 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.938 / 1.95
HALF_FIELD = 45.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.66, None),  # 1: stop
    (3.213, 0.863, (1.545, 55.81)),
    (4.307, 0.311, None),
    (7.806, 0.298, (1.67, 19.39)),
    (6.931, 0.049, None),  # 5
    (7.98, 0.657, (1.545, 55.81)),
    (-17.225, 0.022, None),
    (14.259, 0.387, (1.67, 19.39)),
    (8.707, 0.907, None),
    (108.118, 0.414, (1.661, 20.53)),  # 10
    (17.412, 0.303, None),
    (8.679, 0.525, (1.661, 20.53)),
    (7.334, 0.518, None),
    (3.817, 1.045, (1.545, 55.81)),
    (15.935, 1.883, None),  # 15
    (-3.871, 0.646, (1.545, 55.81)),
    (33.712, 0.375, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.53755, 1.0333e-03, 3.1191e-04, -5.3168e-04, 2.5054e-04, -6.2105e-05, 6.8401e-06, -7.1779e-07, 1.5683e-07, -1.4346e-08),
    3: (-0.6308, -3.9646e-03, 2.0965e-03, -2.4441e-03, 1.126e-03, -3.7767e-04, 7.8339e-05, -8.8937e-06, 6.6576e-07, -1.7262e-08),
    4: (12.292, -1.4856e-02, 2.2339e-03, -3.9662e-03, 2.6544e-03, -1.0903e-03, 2.8339e-04, -4.3427e-05, 3.5254e-06, -1.2219e-07),
    5: (-16.424, -3.1969e-03, 2.2173e-03, -3.5562e-03, 2.7269e-03, -1.2292e-03, 3.3834e-04, -5.5858e-05, 4.9786e-06, -1.5541e-07),
    6: (14.254, -6.7253e-03, -3.2696e-03, 4.1987e-03, -3.4476e-03, 1.7128e-03, -5.7853e-04, 1.1405e-04, -1.0345e-05, 2.2525e-07),
    7: (-18.904, 2.009e-03, -5.0165e-03, 2.3533e-03, -1.3585e-03, 6.3497e-04, -1.9982e-04, 3.6678e-05, -2.9448e-06, 2.3618e-08),
    8: (43.371, 1.0575e-02, -3.0612e-03, -3.24e-04, 2.1817e-04, -3.7007e-05, 1.0626e-06, -8.3522e-07, 6.2292e-07, -1.0543e-07),
    9: (6.6792, 5.6789e-03, -4.5902e-04, -1.1466e-04, -6.0977e-05, 2.3866e-06, 4.1689e-06, 1.2442e-06, -6.5458e-07, 6.0648e-08),
    10: (1546.4, -1.9179e-02, 3.5914e-03, -2.2819e-03, 7.7151e-04, -1.1747e-04, 3.4155e-06, -2.982e-06, 1.2602e-06, -1.2476e-07),
    11: (-76.47, -1.0197e-02, -3.1847e-03, 9.5269e-04, -1.6722e-04, 2.0295e-05, -3.4025e-06, 2.9494e-07, 1.9503e-08, -2.4443e-09),
    12: (-76.964, 7.93e-03, -3.7225e-03, 6.0304e-04, -6.8282e-05, 2.3627e-06, -4.267e-08, 1.7271e-08, -5.8224e-10, -1.3559e-11),
    13: (-54.222, -7.556e-03, 1.8235e-03, -3.4245e-04, 2.2443e-05, 1.8387e-07, -8.9723e-08, -5.732e-10, 5.4714e-10, -2.0598e-11),
    14: (-12.208, 3.7188e-03, -4.1298e-03, 1.1224e-03, -2.1816e-04, 2.8362e-05, -2.3333e-06, 1.158e-07, -3.1471e-09, 3.5789e-11),
    15: (3.7662, 1.3703e-03, -2.6167e-03, 5.5027e-04, -8.2815e-05, 8.5317e-06, -5.6896e-07, 2.3507e-08, -5.4559e-10, 5.4108e-12),
    16: (-0.71113, -9.6965e-03, 1.1905e-03, -7.9418e-05, 7.3301e-06, -5.5837e-07, 2.5442e-08, -6.6036e-10, 9.1243e-12, -5.2399e-14),
    17: (-41.573, -1.108e-02, 1.2984e-03, -1.1958e-04, 8.3471e-06, -4.091e-07, 1.3251e-08, -2.6879e-10, 3.0838e-12, -1.5187e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11586017B2/embodiment-3")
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
