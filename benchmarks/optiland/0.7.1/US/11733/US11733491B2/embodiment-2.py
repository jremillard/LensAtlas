"""US11733491B2/embodiment-2: wide-angle lens, 6 elements, 2.629 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.629 / 2.4
HALF_FIELD = 50.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.27, None),  # 1: stop
    (4.996, 0.21, (1.6701, 19.39)),
    (5.72, 0.082, None),
    (8.381, 0.537, (1.5661, 37.71)),
    (-1.425, 0.03, None),  # 5
    (-16.983, 0.2, (1.6701, 19.39)),
    (2.502, 0.188, None),
    (3.155, 0.305, (1.5444, 55.82)),
    (2.672, 0.309, None),
    (-1.741, 0.775, (1.5346, 55.69)),  # 10
    (-0.616, 0.03, None),
    (2.012, 0.489, (1.6701, 19.39)),
    (0.693, 0.7, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.461, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-72.647, 8.5806e-03, -4.1441e-01, 5.6689e+00, -4.8782e+01, 2.6125e+02, -8.7071e+02, 1.7722e+03, -2.0141e+03, 9.8106e+02),
    3: (-73.723, -9.6931e-02, 6.2722e-02, 2.3153e+00, -4.6912e+01, 4.8066e+02, -2.7125e+03, 8.8359e+03, -1.5493e+04, 1.1444e+04),
    4: (35.606, -2.1655e-01, -3.4843e-01, 3.6715e+00, -2.9453e+01, 1.2167e+02, -1.1199e+02, -8.6561e+02, 3.0932e+03, -3.0643e+03),
    5: (0.10016, 3.1777e-01, -5.0625e+00, 3.558e+01, -1.8386e+02, 6.6809e+02, -1.6343e+03, 2.5434e+03, -2.2686e+03, 8.8463e+02),
    6: (-99.0, 2.7829e-01, -3.9954e+00, 2.3641e+01, -1.0208e+02, 3.0797e+02, -6.2005e+02, 7.8766e+02, -5.6931e+02, 1.7821e+02),
    7: (-50.059, 2.4202e-01, -1.1242e+00, 3.6248e+00, -1.0607e+01, 2.3858e+01, -3.7001e+01, 3.6488e+01, -2.0322e+01, 4.8124e+00),
    8: (-57.083, -2.3164e-01, 1.6351e-02, -2.914e-01, 1.9195e+00, -5.356e+00, 7.0256e+00, -3.187e+00, -7.5294e-01, 7.0798e-01),
    9: (-9.0571, -2.4614e-01, 4.2613e-01, -1.2379e+00, 2.4672e+00, -3.0197e+00, 1.9903e+00, -5.5469e-01, -3.0575e-02, 3.5467e-02),
    10: (-8.2788, -1.5881e-01, 4.8563e-01, -2.021e-01, -2.5257e+00, 7.9719e+00, -1.1404e+01, 8.7847e+00, -3.5341e+00, 5.8343e-01),
    11: (-3.8309, -5.812e-01, 1.6048e+00, -4.0384e+00, 7.4249e+00, -9.4284e+00, 7.8862e+00, -4.0387e+00, 1.1334e+00, -1.3284e-01),
    12: (-0.60385, -3.2286e-02, -5.3946e-02, 2.1701e-03, 3.7598e-02, -3.0757e-02, 1.2021e-02, -2.6107e-03, 3.0269e-04, -1.4632e-05),
    13: (-5.5823, 5.265e-02, -1.0601e-01, 7.2898e-02, -2.952e-02, 7.5304e-03, -1.2192e-03, 1.2092e-04, -6.6589e-06, 1.5457e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11733491B2/embodiment-2")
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
