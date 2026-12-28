"""US11892605B2/table-5: camera lens, 6 elements, 11.6 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.6 / 2.23
HALF_FIELD = 32.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -3.91, None),  # 1: stop
    (9.307, 0.89, (1.5444, 55.82)),
    (-17.651, 0.483, None),
    (4.784, 0.488, (1.64, 23.54)),
    (2.889, 0.811, None),  # 5
    (-16.796, 0.536, (1.5444, 55.82)),
    (-13.886, 0.03, None),
    (15.079, 0.432, (1.64, 23.54)),
    (12.828, 0.42, None),
    (8.898, 0.95, (1.5444, 55.82)),  # 10
    (-9.61, 3.739, None),
    (-8.561, 2.835, (1.5444, 55.82)),
    (12.229, 1.995, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.5674, -6.2307e-05, -6.7634e-05, -2.5029e-05, 1.3043e-05, -2.8434e-06, 3.5904e-07, -2.6728e-08, 1.075e-09, -1.7743e-11),
    3: (-7.6925, 3.3416e-03, -9.481e-04, 2.7714e-04, -5.926e-05, 8.8179e-06, -8.8378e-07, 5.6958e-08, -2.1441e-09, 3.6171e-11),
    4: (-6.6335, -9.66e-03, -2.4058e-03, 9.7829e-04, -1.667e-04, 4.1416e-07, 6.4351e-06, -1.3772e-06, 1.2889e-07, -4.7476e-09),
    5: (-3.4148, -5.1549e-03, -3.2009e-03, 1.2965e-03, -2.7891e-04, 4.7457e-05, -8.0342e-06, 1.0487e-06, -6.6185e-08, 9.6822e-10),
    6: (41.722, 1.3243e-02, -9.3703e-03, 4.6375e-03, -1.9817e-03, 7.063e-04, -1.8216e-04, 2.9243e-05, -2.547e-06, 9.1366e-08),
    7: (25.456, 1.5418e-03, -6.473e-03, 2.7654e-03, -2.7124e-04, -1.5077e-04, 5.4028e-05, -7.2609e-06, 4.3145e-07, -8.7244e-09),
    8: (-29.082, -1.8229e-02, 1.3552e-02, -7.1267e-03, 3.4905e-03, -1.211e-03, 2.6363e-04, -3.4034e-05, 2.3788e-06, -6.9562e-08),
    9: (-5.6939, -2.6903e-02, 1.8261e-02, -8.7828e-03, 3.3605e-03, -8.8064e-04, 1.4363e-04, -1.286e-05, 4.6172e-07, 1.6439e-09),
    10: (1.0795, -1.8362e-02, 7.156e-03, -3.8291e-03, 1.7977e-03, -5.8789e-04, 1.2899e-04, -1.7739e-05, 1.3835e-06, -4.7078e-08),
    11: (8.2539, -2.2777e-03, 1.0291e-03, -8.579e-04, 5.4347e-04, -2.0913e-04, 5.2841e-05, -8.2877e-06, 7.4121e-07, -2.8727e-08),
    12: (-8.1323, -7.7315e-03, 1.8829e-04, 1.4112e-05, -4.1405e-06, 4.8037e-07, -2.0736e-08, 2.8488e-10, 0.0, 0.0),
    13: (2.3764, -4.3433e-03, 1.8399e-04, -8.1697e-06, 2.4346e-07, -3.9072e-09, 2.9494e-11, -9.4742e-14, 7.1991e-17, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892605B2/table-5")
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
