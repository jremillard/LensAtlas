"""US11262530B2/example-7: camera lens, 4 elements, 12 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 12 / 2.8
HALF_FIELD = 12.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (2.5988, 1.316, (1.553, 71.68)),
    (22.5576, 0.2165, None),
    (INF, -0.1724, None),  # 4: stop
    (11.2633, 0.3, (1.661, 20.37)),  # 5
    (5.0332, 1.7232, None),
    (-16.6134, 0.3, (1.535, 55.66)),
    (6.5581, 0.7588, None),
    (INF, 0.4182, (1.661, 20.37)),
    (INF, 0.05, None),  # 10
    (11.1757, 0.3, (1.535, 55.66)),
    (11.6989, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.1201, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.43441e-04, -1.870464e-04, -6.04937e-05, -2.762434e-06, 0.0, 0.0, 0.0),
    3: (0.0, -1.087279e-03, 1.481661e-03, -1.293384e-04, -1.702788e-05, -2.293318e-07, -8.741376e-08, 0.0),
    5: (0.0, -2.04845e-02, 1.888627e-02, -5.96878e-03, 1.114569e-03, -1.056511e-04, 0.0, 0.0),
    6: (-6.06, -1.874233e-02, 3.05713e-02, -1.715101e-02, 7.847718e-03, -2.524851e-03, 4.765406e-04, -4.134003e-05),
    7: (0.0, -6.282669e-02, 2.397201e-02, 1.134866e-01, -1.743152e-01, 1.105866e-01, -3.346821e-02, 3.912551e-03),
    8: (0.0, -1.087712e-01, 1.642859e-01, -9.403562e-02, 1.692484e-02, 5.545004e-03, -1.814042e-03, 0.0),
    9: (0.0, -8.393551e-02, 7.877161e-02, -2.710897e-02, -3.144692e-02, 1.807658e-02, -1.680778e-03, -1.945994e-04),
    10: (0.0, -3.315159e-01, 5.997724e-01, -5.723663e-01, 2.862533e-01, -7.702218e-02, 9.99518e-03, -3.901168e-04),
    11: (0.0, -4.270176e-01, 7.255711e-01, -7.192553e-01, 4.264328e-01, -1.468955e-01, 2.70811e-02, -2.061903e-03),
    12: (-9.0, -9.341958e-02, 7.026835e-02, -5.444581e-02, 4.016551e-02, -1.790453e-02, 3.988995e-03, -3.445289e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262530B2/example-7")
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
