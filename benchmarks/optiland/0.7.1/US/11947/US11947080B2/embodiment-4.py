"""US11947080B2/embodiment-4: miniature camera lens, 7 elements, 6.724 mm, f/1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.724 / 1.48
HALF_FIELD = 41.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.025, None),  # 1: stop
    (2.941, 1.148, (1.5357, 74.64)),
    (8.391, 0.194, None),
    (6.624, 0.351, (1.67, 19.39)),
    (5.456, 0.714, None),  # 5
    (32.387, 0.35, (1.67, 19.39)),
    (11.183, 0.034, None),
    (21.602, 0.741, (1.5444, 55.82)),
    (-15.831, 0.554, None),
    (5.857, 0.461, (1.64, 23.54)),  # 10
    (4.06, 0.273, None),
    (2.886, 0.574, (1.5444, 55.82)),
    (9.668, 1.235, None),
    (-8.837, 0.695, (1.5444, 55.82)),
    (4.023, 0.585, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.062, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.30908, -1.9885e-03, 4.6077e-04, -9.4815e-04, 7.3805e-04, -3.6634e-04, 1.1105e-04, -2.0494e-05, 2.1069e-06, -9.51e-08),
    3: (-21.759, -4.7544e-03, 1.0962e-03, 2.8535e-04, -3.2604e-04, 1.5194e-04, -4.5596e-05, 8.4249e-06, -8.6025e-07, 3.6281e-08),
    4: (8.2123, -1.8258e-02, 3.0331e-03, 6.1176e-04, -2.8613e-04, -9.7112e-05, 9.9371e-05, -3.2149e-05, 5.0235e-06, -3.177e-07),
    5: (6.3313, -1.1287e-02, 1.8045e-03, 4.912e-04, 4.494e-04, -9.5368e-04, 6.0136e-04, -1.9534e-04, 3.2851e-05, -2.2704e-06),
    6: (-99.589, -2.1515e-02, 1.7095e-04, -3.378e-03, 3.7976e-03, -2.8618e-03, 1.3829e-03, -4.1181e-04, 6.9337e-05, -5.0046e-06),
    7: (-159.14, -2.044e-02, 2.0375e-02, -3.146e-02, 2.1843e-02, -8.5027e-03, 1.9652e-03, -2.6678e-04, 2.0652e-05, -7.9631e-07),
    8: (96.336, -2.8285e-02, 4.2069e-02, -5.253e-02, 3.6828e-02, -1.5455e-02, 4.0235e-03, -6.4239e-04, 5.8274e-05, -2.3281e-06),
    9: (-94.348, -2.2275e-02, 9.6162e-03, -7.4455e-03, 4.0398e-03, -1.406e-03, 3.0397e-04, -3.8583e-05, 2.3417e-06, -2.245e-08),
    10: (-67.813, -1.269e-03, -4.3166e-03, 6.1021e-03, -5.0922e-03, 2.3016e-03, -6.2381e-04, 1.0126e-04, -9.1255e-06, 3.508e-07),
    11: (-26.07, -3.5781e-02, 2.0202e-02, -8.1474e-03, 1.9995e-03, -3.0973e-04, 2.885e-05, -1.3946e-06, 1.5929e-08, 8.6528e-10),
    12: (-7.1794, -1.7735e-02, 5.9425e-03, -2.9992e-03, 8.8754e-04, -2.1151e-04, 3.6617e-05, -4.0059e-06, 2.4078e-07, -5.9534e-09),
    13: (-81.174, 1.6805e-02, -1.0638e-02, 3.4717e-03, -9.4574e-04, 1.7657e-04, -2.1077e-05, 1.535e-06, -6.1704e-08, 1.0435e-09),
    14: (1.7973, -4.6922e-02, 1.1625e-02, -1.9791e-03, 2.5126e-04, -2.1491e-05, 1.1821e-06, -4.0108e-08, 7.6596e-10, -6.3135e-12),
    15: (-22.226, -1.8006e-02, 2.6782e-03, -2.5955e-04, 1.0137e-05, 4.4993e-07, -6.9147e-08, 3.1531e-09, -6.4698e-11, 4.9634e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11947080B2/embodiment-4")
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
