"""US11209612B2/embodiment-3: wide-angle lens, 6 elements, 2.88 mm, f/2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.88 / 2.53
HALF_FIELD = 48.465

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (5.597, 0.22, (1.5445, 55.99)),
    (9.127, 0.103, None),
    (-2.787, 0.507, (1.5445, 55.99)),
    (-1.791, 0.03, None),  # 5
    (1.559, 0.333, (1.615, 25.92)),
    (1.678, 0.448, None),
    (-8.86, 0.512, (1.5352, 56.09)),
    (-1.624, 0.126, None),
    (-0.741, 0.418, (1.6713, 19.24)),  # 10
    (-1.371, 0.1, None),
    (0.851, 0.56, (1.5352, 56.09)),
    (0.972, 1.185, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.5635e-03, -1.4699e-02, -8.1147e-01, 6.6669e-01, 3.5297e+00, -1.0383e+01, 1.291e+01),
    3: (0.0, 1.9269e-01, -1.2632e-01, -1.085e+00, 1.3574e-01, 1.3985e+00, 1.0036e+00, 1.6328e+01),
    4: (-13.636, 2.0301e-01, -4.1491e-01, 2.1147e-02, 1.0258e+00, -2.4802e+00, -2.0382e+01, 6.7472e+01),
    5: (-0.17693, -1.0032e-01, 1.1798e-01, -2.4106e-01, 6.6393e-01, -6.3096e-01, -9.0177e-01, 2.5258e+00),
    6: (-6.7074, -5.7161e-02, -1.1036e-01, 1.504e-01, -1.3649e-01, -4.3e-02, 2.1786e-01, -1.0663e-01),
    7: (-2.9442, -6.4132e-02, -1.2263e-01, 5.4798e-02, -9.7592e-02, 2.9217e-01, -4.0987e-01, 1.8435e-01),
    8: (0.0, -7.2905e-02, 9.0602e-02, 1.6804e-02, -4.6615e-02, -2.4941e-02, 3.6015e-02, -4.5834e-03),
    9: (0.83003, -5.818e-02, 1.0003e-01, 2.3715e-02, -1.0028e-02, -5.2081e-05, -7.7443e-03, 1.7335e-02),
    10: (-4.483, 3.1456e-02, 6.7329e-03, -5.1697e-03, -4.8014e-03, -4.3744e-03, 6.3948e-03, -2.2702e-03),
    11: (-6.628, 4.8547e-02, -1.9786e-05, 1.4367e-03, -7.6209e-04, -2.0085e-04, 6.557e-05, -5.1749e-06),
    12: (-2.7825, -6.2913e-02, 4.8102e-03, 2.0333e-04, -1.4871e-06, 4.7918e-07, -1.8461e-07, -2.1825e-08),
    13: (-2.4355, -5.9007e-02, 7.5106e-03, -5.0853e-04, 3.949e-06, -4.8066e-07, -1.739e-08, 1.9424e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209612B2/embodiment-3")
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
