"""US10641994B2/embodiment-2: wide-angle lens, 6 elements, 3.404 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.404 / 1.9
HALF_FIELD = 45.895

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.121, None),  # 1: stop
    (2.517, 0.3, (1.3463, 38)),
    (3.154, 0.046, None),
    (3.723, 0.701, (1.7816, 55.9)),
    (77.584, 0.043, None),  # 5
    (5.668, 0.247, (1.5958, 23.5)),
    (2.717, 0.213, None),
    (8.738, 0.365, (1.5668, 55.8)),
    (-8.383, 0.381, None),
    (-4.789, 0.213, (1.554, 21.4)),  # 10
    (-13.27, 0.316, None),
    (1.113, 0.747, (1.5836, 55.7)),
    (1.018673, 0.509, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.504, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36607, -1.641141e-02, 2.178792e-03, -1.5681725e-02, 1.2225342e-02, -1.3008713e-02, 4.07559e-04, -9.36e-03),
    3: (3.016, -3.2056685e-02, -4.5987444e-02, 4.2208986e-02, 5.541153e-03, -1.3964405e-02, 2.806521e-03, -2.03768e-03),
    4: (-2.0053, 1.2698692e-02, -4.0166e-02, 6.330056e-03, 4.321446e-02, -2.3746361e-02, -1.406275e-03, -3.73081e-04),
    5: (-1060500.0, -1.9402968e-02, 9.556962e-03, -1.2870636e-01, 7.4334119e-02, 1.4740111e-02, -1.465139e-02, 2.73e-04),
    6: (11.494, -1.1771033e-01, 3.257652e-03, -3.648589e-02, -3.1453713e-02, 8.7109878e-02, -3.1072511e-02, 1.88969e-04),
    7: (-18.089, -1.8391385e-02, 3.5746846e-02, -1.3056392e-01, 1.9299578e-01, -1.3166809e-01, 3.1944133e-02, 8.13639e-04),
    8: (5.5159, -2.4994228e-02, -2.3647202e-02, 6.7423312e-02, -5.7813553e-02, -1.234992e-03, 2.625252e-02, -1.27e-02),
    9: (25.228, -2.4990469e-02, -6.0817667e-02, 1.3030761e-01, -9.7022559e-02, 4.161861e-02, -7.274164e-03, -9.37e-05),
    10: (-47.662, 1.1474186e-01, -2.8905345e-01, 3.9554008e-01, -4.38131e-01, 3.0502683e-01, -1.16e-01, 1.8068279e-02),
    11: (-13584.0, -9.979409e-02, 2.0574323e-01, -2.6242577e-01, 1.7476847e-01, -6.514848e-02, 1.2660321e-02, -9.89e-04),
    12: (-3.2897, -9.979409e-02, 2.8902067e-02, -3.54041e-03, 3.03983e-05, 4.59769e-05, 2.85836e-06, -9.59e-07),
    13: (-3.5873, -1.327499e-01, 1.6691767e-02, -2.719838e-03, 1.86e-04, 3.29e-06, -8.03e-07, 6.12e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10641994B2/embodiment-2")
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
