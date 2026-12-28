"""US10816773B2/embodiment-1: miniature camera lens, 6 elements, 3.634 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.634 / 2.05
HALF_FIELD = 38.585

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.825, 0.215, (1.893, 20.36)),
    (1.386, 0.035, None),
    (1.308, 0.54, (1.545, 55.99)),
    (8.013, 0.188, None),  # 5
    (2.642, 0.22, (1.661, 20.37)),
    (2.59, 0.355, None),
    (-5.224, 0.384, (1.535, 56.09)),
    (-2.246, 0.403, None),
    (-0.92, 0.284, (1.671, 19.24)),  # 10
    (-1.103, 0.035, None),
    (2.273, 0.942, (1.713, 53.87)),
    (1.439, 0.791, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36276, -1.0789e-01, 3.968e-02, -3.6414e-02, -2.1303e-02, -3.9348e-03, 9.6763e-02, -6.5622e-02),
    3: (-3.0049, -1.5915e-01, 1.7437e-01, -3.6367e-02, -2.5519e-01, 1.1111e-01, 3.789e-01, -3.0066e-01),
    4: (0.57564, -2.8777e-01, 2.9837e-01, -2.1895e-01, -1.5917e-01, 1.4905e-01, 1.833e-01, -2.2769e-01),
    5: (-299.56, -3.2533e-02, -1.9002e-03, -4.0616e-02, -1.4177e-02, 2.5474e-02, -4.2843e-02, 3.3801e-02),
    6: (-3.6619, -1.8697e-01, -2.4838e-02, -5.6097e-02, 7.448e-02, -3.0925e-03, -1.0717e-01, 1.5324e-01),
    7: (-2.8254, -1.0761e-01, -7.3907e-02, 5.4075e-02, 6.9822e-02, -7.9093e-02, -9.2119e-02, 1.4025e-01),
    8: (0.0, -1.1741e-01, -4.0373e-03, 7.9888e-03, -1.2462e-02, 4.9107e-03, 9.2119e-03, -2.9027e-02),
    9: (2.6812, -1.0732e-01, 5.5726e-02, 1.8919e-02, 1.4695e-03, 5.5412e-03, 5.0616e-03, 1.715e-03),
    10: (-3.9799, -8.1667e-02, -4.5123e-04, -8.9397e-04, -1.7656e-04, -1.8829e-03, -1.5388e-03, 5.4713e-04),
    11: (-3.0769, 2.1488e-03, -2.6598e-02, 1.4236e-03, 1.1697e-03, 4.9493e-04, 2.1612e-04, -6.0325e-05),
    12: (-16.201, -9.2293e-02, 1.6584e-02, -9.16e-06, -9.7225e-05, 1.6249e-06, -2.7397e-06, 2.8218e-07),
    13: (-7.5887, -4.1634e-02, 8.1604e-03, -1.1835e-03, 6.8924e-05, -1.7615e-06, 2.3168e-07, 1.7438e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10816773B2/embodiment-1")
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
