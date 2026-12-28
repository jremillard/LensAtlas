"""US10830999B2/embodiment-3: miniature camera lens, 6 elements, 3.522 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.522 / 2.2
HALF_FIELD = 39.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.669, 0.214, (1.661, 20.373)),
    (1.277, 0.048, None),
    (1.594, 0.467, (1.545, 55.987)),
    (13.022, 0.179, None),  # 5
    (1.984, 0.263, (1.545, 55.987)),
    (2.765, 0.325, None),
    (-5.421, 0.357, (1.535, 56.093)),
    (-2.248, 0.401, None),
    (-1.0, 0.35, (1.893, 20.362)),  # 10
    (-1.256, 0.03, None),
    (3.169, 1.032, (1.883, 40.765)),
    (1.78, 0.725, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1265, -1.0753e-01, 2.6534e-02, -9.4534e-02, -1.7056e-02, 6.2685e-02, 1.5562e-01, -1.7985e-01),
    3: (-1.8347, -1.2144e-01, 1.8737e-01, -3.2406e-01, -2.2758e-01, 4.533e-01, 3.9622e-01, -5.5153e-01),
    4: (1.1858, -1.3947e-01, 1.6632e-01, -2.326e-01, -2.3168e-01, 1.5486e-01, 5.0382e-01, -4.067e-01),
    5: (124.94, -2.03e-01, 1.551e-01, -1.1174e-01, 8.1538e-02, -3.0826e-02, -1.6785e-01, 2.1525e-01),
    6: (-2.8979, -1.7324e-01, 1.8302e-02, -8.9731e-02, 1.5267e-01, 4.3495e-02, -2.7533e-01, 2.0871e-01),
    7: (-0.22103, -7.841e-02, -1.3452e-01, -1.8507e-02, 1.5497e-01, -9.7568e-02, -1.3019e-01, 1.1038e-01),
    8: (0.0, -1.0581e-01, -2.2074e-02, -9.7984e-02, -3.4261e-02, 4.8928e-02, 4.035e-02, -3.3322e-02),
    9: (3.1271, -7.0903e-02, 1.8878e-02, 1.698e-03, -2.2692e-02, 1.3132e-02, 2.5178e-02, 1.2705e-02),
    10: (-4.0242, -9.0104e-02, -3.6147e-03, -2.8971e-02, 1.1703e-02, 1.2093e-02, -8.625e-03, -2.925e-03),
    11: (-3.059, -1.2581e-02, -2.2531e-02, 6.1207e-03, 2.1594e-03, 3.2078e-04, 1.951e-04, -1.3071e-04),
    12: (-26.204, -1.0433e-01, 1.6268e-02, 5.0743e-04, 7.9586e-05, -4.8036e-05, -2.5712e-05, 5.3041e-06),
    13: (-10.129, -4.6276e-02, 9.9623e-03, -1.8035e-03, 1.5045e-04, -1.8407e-06, -6.7241e-07, 3.5328e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10830999B2/embodiment-3")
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
