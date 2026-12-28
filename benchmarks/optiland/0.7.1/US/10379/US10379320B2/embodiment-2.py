"""US10379320B2/embodiment-2: miniature camera lens, 6 elements, 3.562 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.562 / 1.8
HALF_FIELD = 44.595

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.047, None),  # 1: stop
    (4.036, 0.463, (1.544, 56.1)),
    (5.239, 0.038, None),
    (5.626, 0.622, (1.77818, 30.31)),
    (-19.34, 0.073, None),  # 5
    (-5.897, 0.254, (1.615, 25.3)),
    (-2.23, 0.162, None),
    (-1.708, 0.251, (1.708817, 16.56)),
    (-7.002, 0.14, None),
    (5.15, 0.967, (1.544, 56.2)),  # 10
    (-1.865, 0.787, None),
    (-5.239, 0.341, (1.526, 53.1)),
    (2.69164, 0.544, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.412, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.6515, -1.304301e-02, -2.0747815e-02, -1.3915237e-02, -2.1241179e-02, 3.0475422e-02, -1.5850572e-02, 3.324746e-03),
    3: (17.845, -2.1507506e-01, 7.1038922e-02, -2.4939034e-02, 1.1454274e-02, -1.81496e-03, -2.770508e-03, -1.119521e-03),
    4: (19.251, -1.8580544e-01, 3.7790537e-02, 1.6925615e-02, -2.0749421e-02, 1.2080982e-02, -1.0194189e-02, 2.308801e-03),
    5: (-216.46, -9.3743876e-02, -1.6572212e-01, 1.6641847e-01, -5.2235211e-02, 3.330935e-03, -8.19089e-04, 3.43e-04),
    6: (8.8631, -5.592061e-02, -1.7542522e-01, 1.3506144e-01, 3.712755e-03, -9.583337e-03, -3.236732e-03, 1.082103e-03),
    7: (-2.666, -2.0874762e-02, -7.9175561e-02, 8.5929136e-02, -1.7965579e-02, 2.69401e-03, -2.09677e-03, 4.03862e-04),
    8: (-0.23774, -1.1710973e-02, 5.8275738e-02, 2.8425875e-02, -1.3339107e-02, -5.322677e-03, 2.353803e-03, -4.99e-05),
    9: (-35.965, -7.1225666e-02, 8.1371674e-02, -1.6074989e-02, -7.64541e-04, 9.95868e-04, -1.73093e-04, -1.26e-05),
    10: (6.868, -5.9763862e-02, 1.7843151e-02, -2.2533549e-02, 7.08834e-03, -8.73877e-04, -1.06e-05, 8.37977e-05),
    11: (0.046954, 9.2601561e-02, -3.0571381e-02, 2.683997e-03, -9.81427e-05, -5.28724e-05, 9.97917e-05, -1.34e-05),
    12: (2.8098, 9.2601561e-02, -4.623548e-02, 2.4515323e-02, -7.206416e-03, 5.07117e-04, 1.83293e-04, -2.72e-05),
    13: (-0.60932, 1.9570135e-02, 6.64569e-03, -4.41239e-04, -4.83e-05, 1.14e-05, -7.86e-07, 1.84e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10379320B2/embodiment-2")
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
