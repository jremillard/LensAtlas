"""US11808922B2/embodiment-4: wide-angle lens, 6 elements, 2.259 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.259 / 2.2
HALF_FIELD = 58.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.748, None),  # 1: stop
    (21.054, 0.222, (1.5444, 55.82)),
    (2.078, 0.479, None),
    (3.02, 0.773, (1.5444, 55.82)),
    (-1.996, 0.129, None),  # 5
    (-225.579, 0.23, (1.661, 20.53)),
    (3.999, 0.168, None),
    (2.921, 0.469, (1.5444, 55.82)),
    (2.874, 0.279, None),
    (4.908, 0.596, (1.5444, 55.82)),  # 10
    (-1.028, 0.155, None),
    (1.507, 0.369, (1.661, 20.53)),
    (0.642, 0.597, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.424, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-200.0, 5.0178e-01, -6.1116e-01, 6.1985e-01, -3.3102e-01, -1.6978e-01, 2.6011e-01, -7.578e-02),
    3: (-0.11395, 7.348e-01, -3.15e-01, -8.2781e-01, 5.8228e+00, -1.0468e+01, 4.5229e+00, 1.6316e+00),
    4: (-21.363, 1.2933e-01, 1.5782e-02, -1.5205e+00, 8.1308e+00, -2.8939e+01, 5.4219e+01, -4.3506e+01),
    5: (-2.6115, -1.5216e-01, -6.674e-01, 2.6089e+00, -6.2788e+00, 7.4588e+00, -3.6973e+00, -2.6994e-02),
    6: (-200.0, -9.6941e-02, -7.5157e-01, 1.3251e+00, -9.2433e-02, -4.0042e+00, 5.8617e+00, -2.4445e+00),
    7: (-200.0, 1.8818e-01, -9.1264e-01, 1.8511e+00, -2.4085e+00, 1.9624e+00, -9.4432e-01, 2.3345e-01),
    8: (-15.454, -3.3288e-01, 9.0483e-01, -1.5398e+00, 1.7332e+00, -1.2137e+00, 4.7893e-01, -8.2451e-02),
    9: (-58.62, -1.4117e-01, -3.988e-01, 1.0185e+00, -1.2655e+00, 9.2594e-01, -3.5191e-01, 5.2404e-02),
    10: (3.492, 2.6515e-01, -3.9602e-01, 3.5401e-01, -2.4373e-01, 9.3333e-02, -1.6977e-02, 1.1434e-03),
    11: (-5.9283, 2.9328e-01, 6.8693e-02, -3.1439e-01, 2.2293e-01, -7.7206e-02, 1.3475e-02, -9.3418e-04),
    12: (-4.197, -1.203e-01, -4.4724e-03, -3.9263e-02, 5.538e-02, -2.8909e-02, 6.956e-03, -6.3491e-04),
    13: (-3.9391, -8.5903e-02, -2.0386e-03, 1.7769e-02, -8.7059e-03, 1.951e-03, -2.1553e-04, 9.6461e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11808922B2/embodiment-4")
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
