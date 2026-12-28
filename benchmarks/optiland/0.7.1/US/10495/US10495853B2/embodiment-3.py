"""US10495853B2/embodiment-3: miniature camera lens, 6 elements, 3.993 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.993 / 2.2
HALF_FIELD = 44.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (2.329, 0.349, (1.603, 65.44)),
    (6.155, 0.086, None),
    (2.617, 0.23, (1.6713, 19.24)),
    (2.37, 0.385, None),  # 5
    (-17.876, 0.23, (1.6713, 19.24)),
    (9.739, 0.05, None),
    (10.778, 0.714, (1.5352, 56.09)),
    (-5.069, 0.593, None),
    (8.457, 0.582, (1.5352, 56.09)),  # 10
    (-2.153, 0.788, None),
    (-2.012, 0.31, (1.7292, 54.68)),
    (6.915, 0.177, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.98835, 2.2998e-02, 3.2536e-03, 1.1743e-02, 2.3586e-03, -1.549e-03, 6.2841e-03, 0.0),
    3: (-120.0, 3.3559e-02, -2.2929e-02, 3.87e-02, 3.538e-02, -2.643e-02, -6.0159e-02, 5.7717e-02),
    4: (0.37239, -9.0522e-02, 3.6619e-02, 1.6302e-02, -1.7131e-02, -1.0437e-02, 2.7392e-03, -2.2713e-03),
    5: (0.0, -6.7853e-02, -5.7337e-03, 1.2945e-02, -3.611e-03, -1.5347e-02, -3.9928e-04, -2.465e-03),
    6: (0.0, -8.865e-02, -2.2057e-02, -5.8615e-04, -1.0654e-02, -7.1986e-03, 1.1272e-03, 6.5124e-03),
    7: (55.339, -9.4597e-02, 2.8439e-02, 6.8278e-03, -1.2061e-02, 6.6522e-03, -1.6669e-03, 0.0),
    8: (31.853, -8.192e-02, 4.4839e-02, -5.4975e-03, -1.4797e-03, 5.6511e-04, -2.8281e-04, 2.9143e-05),
    9: (2.7058, -7.2638e-02, 5.2766e-04, -4.1095e-03, 3.3601e-03, -1.7593e-03, 8.3231e-05, 3.6312e-04),
    10: (10.0, -4.3673e-02, 9.5751e-03, -4.5505e-03, 2.9887e-04, -1.0319e-05, 6.5077e-07, 1.4244e-06),
    11: (-0.79799, 3.2262e-02, 5.715e-03, -2.1291e-03, 2.3097e-04, -5.795e-06, -5.26e-07, 1.671e-08),
    12: (-4.5982, -3.2067e-02, 6.7306e-03, 1.032e-04, -7.1162e-05, -5.6182e-06, 1.4174e-06, -5.8035e-08),
    13: (3.5058, -3.2015e-02, 3.4879e-03, -2.6087e-04, 8.1835e-06, -4.3593e-06, 7.7419e-07, -3.9129e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10495853B2/embodiment-3")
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
