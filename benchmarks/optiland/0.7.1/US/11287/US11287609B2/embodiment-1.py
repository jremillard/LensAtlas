"""US11287609B2/embodiment-1: miniature camera lens, 7 elements, 4.769 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.769 / 1.75
HALF_FIELD = 39.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.254, None),  # 1: stop
    (3.165, 0.328, (1.9135, 37.6)),
    (5.738, 0.031, None),
    (2.778, 0.395, (1.5468, 55.81)),
    (2.994, 0.528, None),  # 5
    (-78.987, 0.315, (2.0017, 20.71)),
    (9.108, 0.025, None),
    (23.602, 1.015, (1.5468, 55.81)),
    (6.252, 0.028, None),
    (3.617, 0.561, (1.6407, 23.82)),  # 10
    (2.895, 0.038, None),
    (2.239, 0.438, (1.5462, 55.82)),
    (-31.831, 0.229, None),
    (1.807, 0.898, (1.5363, 55.69)),
    (1.445, 0.54, None),  # 15
    (INF, 0.21, (1.5183, 64.17)),
    (INF, 0.991, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.5466, -7.653e-03, -1.9415e-03, 2.2693e-04, 9.4677e-04, -7.2005e-04, 1.6283e-04, 1.4202e-06),
    3: (-21.786, -2.9383e-02, 3.343e-02, -1.7802e-02, 5.406e-03, -1.1254e-03, 3.4037e-04, -5.7485e-05),
    4: (2.1753, -7.2024e-02, 5.6229e-02, -3.0692e-02, 1.0538e-02, -4.0671e-03, 1.2306e-03, -3.2946e-06),
    5: (4.1342, -2.2785e-02, -3.9444e-02, 6.0281e-02, -9.143e-02, 6.8399e-02, -2.7421e-02, 4.5719e-03),
    6: (-6108.0, -7.5636e-02, 6.255e-02, -1.5032e-01, 1.6592e-01, -1.0337e-01, 3.4989e-02, -4.363e-03),
    7: (-66.14, -6.5637e-02, 1.0163e-01, -1.8078e-01, 1.6805e-01, -9.0066e-02, 2.801e-02, -3.8172e-03),
    8: (146.79, -4.1019e-02, 8.9093e-02, -1.0714e-01, 6.2014e-02, -1.6809e-02, 2.0792e-03, -9.561e-05),
    9: (-1158.8, -1.1544e-01, 4.6673e-02, -2.8311e-02, 9.9993e-03, 5.8223e-04, -1.3496e-03, 2.7614e-04),
    10: (-204.77, -1.0224e-02, -2.2936e-02, 3.819e-02, -3.7936e-02, 1.7058e-02, -3.4862e-03, 2.7134e-04),
    11: (-34.054, -1.0185e-01, 5.0815e-02, 1.3846e-02, -2.9953e-02, 1.3005e-02, -2.3795e-03, 1.6459e-04),
    12: (-9.6604, 2.6455e-02, -1.0165e-01, 8.4289e-02, -3.8011e-02, 8.8682e-03, -1.0239e-03, 4.932e-05),
    13: (79.447, 8.6826e-02, -1.191e-01, 7.1141e-02, -2.3291e-02, 4.2707e-03, -4.0695e-04, 1.5513e-05),
    14: (-2.9269, -1.6138e-01, 4.5826e-02, -4.6126e-03, -1.653e-04, 7.7738e-05, -6.3161e-06, 1.6987e-07),
    15: (-2.552, -9.4778e-02, 3.4255e-02, -7.7323e-03, 1.0692e-03, -8.7528e-05, 3.9029e-06, -7.3085e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287609B2/embodiment-1")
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
