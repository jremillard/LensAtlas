"""US12158562B2/example-5: miniature camera lens, 7 elements, 6.66 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.66 / 1.88
HALF_FIELD = 42.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.8491, 0.6264, (1.535, 55.69)),  # 1
    (4.9699, 0.1774, None),
    (INF, -0.0065, None),  # 3: stop
    (5.0059, 0.6344, (1.535, 55.69)),
    (-51.6314, 0.03, None),  # 5
    (18.5617, 0.3003, (1.661, 20.37)),
    (5.3369, 0.5378, None),
    (-335.7082, 0.4118, (1.535, 55.69)),
    (-17.0035, 0.5463, None),
    (-9.4226, 0.3964, (1.661, 20.37)),  # 10
    (17.3629, 0.1934, None),
    (3.0369, 1.0799, (1.614, 25.59)),
    (8.949, 0.8812, None),
    (5.7421, 0.7928, (1.535, 55.69)),
    (2.3139, 0.5, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.6659, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.199586, 5.245167e-03, -5.741877e-03, 6.08393e-03, -8.08574e-03, 5.866349e-03, -2.70003e-03, 7.590264e-04, -1.16055e-04, 7.338916e-06),
    2: (-44.93087, 2.631316e-02, -4.680947e-02, 4.010724e-02, -3.278561e-02, 2.089548e-02, -8.792292e-03, 2.274092e-03, -3.277325e-04, 2.010322e-05),
    4: (-81.97176, 6.673081e-02, -9.864369e-02, 1.043299e-01, -8.518309e-02, 5.119225e-02, -2.033712e-02, 4.973317e-03, -6.761049e-04, 3.888633e-05),
    5: (0.0, 1.624328e-02, -4.200194e-02, 4.942477e-02, -4.660586e-02, 3.553251e-02, -1.897738e-02, 6.269674e-03, -1.13055e-03, 8.46065e-05),
    6: (0.0, 1.029185e-02, -3.784478e-02, 5.356459e-02, -5.439315e-02, 4.181749e-02, -2.240405e-02, 7.589706e-03, -1.429803e-03, 1.132318e-04),
    7: (-1.51215, -1.145337e-03, 5.293003e-04, 8.317881e-04, 1.748757e-03, -2.047699e-03, 9.781831e-04, -1.58418e-04, -6.601704e-06, 2.992569e-06),
    8: (0.0, -1.64059e-02, -6.796707e-03, 1.100833e-02, -2.073553e-02, 2.168524e-02, -1.32691e-02, 4.815605e-03, -9.369109e-04, 7.420816e-05),
    9: (0.0, -1.383998e-02, 5.643065e-04, -3.536202e-03, -7.292038e-04, 2.853197e-03, -1.925335e-03, 6.816645e-04, -1.217585e-04, 8.327172e-06),
    10: (8.265831, -1.782418e-02, 1.865238e-02, -1.062538e-02, 3.006705e-03, -7.751497e-04, 2.927281e-04, -7.608193e-05, 9.665603e-06, -4.721965e-07),
    11: (0.0, -8.604971e-02, 5.272496e-02, -2.634096e-02, 9.609442e-03, -2.673062e-03, 5.530074e-04, -7.524689e-05, 5.742353e-06, -1.831149e-07),
    12: (-4.336249, -4.994589e-02, 2.529436e-02, -1.300656e-02, 4.51366e-03, -1.108976e-03, 1.894923e-04, -2.123831e-05, 1.386309e-06, -3.925992e-08),
    13: (3.812861, 5.142495e-03, -4.455373e-03, 4.132758e-04, 5.467905e-05, -2.070128e-05, 2.77187e-06, -2.019846e-07, 7.930392e-09, -1.313154e-10),
    14: (-4.962131, -7.042273e-02, 2.058693e-02, -4.864573e-03, 7.741982e-04, -7.770472e-05, 4.890172e-06, -1.880802e-07, 4.053267e-09, -3.761003e-11),
    15: (-6.431913, -3.205305e-02, 7.687149e-03, -1.3852e-03, 1.560256e-04, -1.121192e-05, 5.261856e-07, -1.58112e-08, 2.774619e-10, -2.16256e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12158562B2/example-5")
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
