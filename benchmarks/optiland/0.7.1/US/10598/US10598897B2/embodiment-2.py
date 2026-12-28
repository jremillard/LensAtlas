"""US10598897B2/embodiment-2: miniature camera lens, 6 elements, 3.778 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.778 / 2.15
HALF_FIELD = 38.205

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.344, 0.23, (1.5352, 56.09)),
    (1.45, 0.056, None),
    (1.046, 0.3, (1.5352, 56.09)),
    (1.998, 0.246, None),  # 5
    (2.822, 0.23, (1.8467, 23.78)),
    (1.798, 0.113, None),
    (7.434, 0.699, (1.5352, 56.09)),
    (-1.802, 0.896, None),
    (-1.614, 0.405, (1.6397, 23.53)),  # 10
    (-2.547, 0.067, None),
    (1.692, 0.758, (1.8475, 43.03)),
    (1.302, 0.491, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3585, -3.6496e-02, 9.9116e-02, -2.9886e-04, 4.4492e-02, -2e-01, 2.7459e-01, -8.1182e-02),
    3: (-7.4781, -2.3439e-01, 2.6481e-01, 1.7482e-01, -3.5437e-01, 5.8817e-02, 1.3969e-01, 1.0999e-01),
    4: (0.0, -4.2202e-01, 1.9873e-01, -1.4676e-01, -1.5414e-01, 4.5386e-02, 1.3224e-01, -1.3093e-01),
    5: (1.6217, 7.4597e-02, -2.8409e-01, 1.0764e-01, -5.3377e-03, -4.0855e-02, -4.4787e-02, 1.7269e-02),
    6: (-5.3036, -2.6092e-01, 1.1172e-01, -1.588e-02, -4.4956e-03, 6.0151e-03, 3.7004e-03, -2.14e-03),
    7: (-1.2584, -3.0383e-01, 1.8295e-01, -6.1603e-02, 6.4669e-03, 1.1829e-03, 5.9466e-03, -3.8928e-04),
    8: (-2.4487, -3.8034e-02, -3.3699e-02, 4.9311e-02, -9.4593e-03, -3.6547e-03, 4.2114e-03, -8.649e-04),
    9: (-0.35977, -2.1393e-02, -1.7448e-02, 1.8538e-02, -4.2536e-03, -2.364e-03, 2.4571e-03, 2.0194e-03),
    10: (-17.432, -4.2795e-02, 9.3191e-03, 1.452e-03, -5.5494e-04, 2.2341e-04, -7.139e-07, -2.0086e-06),
    11: (0.0, 1.675e-02, 3.7677e-03, 3.2505e-04, 3.9828e-04, 3.7326e-05, -8.5723e-07, -4.4483e-07),
    12: (-11.87, -1.0328e-01, 1.9633e-02, -1.9627e-03, 4.2501e-05, -4.6427e-05, 3.8328e-06, 4.5359e-06),
    13: (-5.8552, -5.9705e-02, 1.4395e-02, -2.3439e-03, 1.0735e-04, 1.8506e-05, -2.4677e-06, 6.1553e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10598897B2/embodiment-2")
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
