"""US10649180B2/embodiment-3: miniature camera lens, 6 elements, 3.787 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.787 / 2.2
HALF_FIELD = 38.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.784, 0.235, (1.5352, 56.09)),
    (1.433, 0.03, None),
    (1.035, 0.285, (1.5935, 67)),
    (2.138, 0.269, None),  # 5
    (2.947, 0.23, (1.6713, 19.24)),
    (1.818, 0.137, None),
    (6.373, 0.689, (1.5352, 56.09)),
    (-2.419, 1.0, None),
    (-2.765, 0.4, (1.6613, 20.37)),  # 10
    (-3.063, 0.03, None),
    (1.717, 0.7, (1.6355, 23.97)),
    (1.117, 0.406, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.6305, -2.531e-02, 2.5988e-02, 3.7089e-02, 1.5883e-03, -1.6008e-01, 3.0139e-01, -1.4806e-01),
    3: (-6.6617, -3.2501e-01, 2.9065e-01, 2.6312e-01, -5.3069e-01, 1.6303e-02, 5.8766e-01, -3.1946e-01),
    4: (-0.046737, -4.5488e-01, 2.3914e-01, -2.5034e-01, -1.0474e-01, 1.3496e-01, 1.6042e-01, -2.1884e-01),
    5: (2.013, 1.3221e-01, -3.6566e-01, 1.0954e-01, 4.6578e-02, -2.2187e-03, -6.8434e-02, 1.6862e-02),
    6: (-1.6362, -2.55e-01, 1.416e-01, 1.5083e-02, -1.3217e-02, -1.4276e-02, 4.4305e-03, 2.5183e-03),
    7: (-0.75642, -3.1188e-01, 2.0083e-01, -4.4751e-02, 8.1093e-03, -3.4868e-03, 8.9721e-04, 1.0385e-03),
    8: (-38.597, -3.1501e-02, -2.508e-02, 4.845e-02, -4.5806e-03, -6.1384e-03, 4.8553e-05, 9.6269e-04),
    9: (-0.28078, -1.8918e-02, 4.8864e-05, 8.9611e-03, -1.9893e-03, -1.7224e-03, 1.3886e-03, 3.1265e-04),
    10: (-77.751, -2.5099e-02, -2.3175e-03, -1.8848e-04, 9.2973e-04, -3.2933e-05, -2.2428e-04, 5.8866e-05),
    11: (0.90262, 1.1125e-02, -1.0179e-02, 4.6817e-03, -2.9136e-04, 6.9282e-06, 3.996e-05, -7.7486e-06),
    12: (-20.016, -1.3749e-01, 2.4528e-02, -2.0556e-03, 1.527e-04, 7.2524e-05, -2.8569e-06, 0.0),
    13: (-5.6051, -5.5601e-02, 1.2834e-02, -2.0863e-03, 1.432e-04, 1.1271e-06, -4.7309e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10649180B2/embodiment-3")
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
