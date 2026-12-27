"""US11467373B2/embodiment-3: wide-angle lens, 4 elements, 1.209 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.209 / 2.05
HALF_FIELD = 50.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.567, None),  # 1: stop
    (13.294, 0.209, (1.6153, 25.94)),
    (1.905, 0.412, None),
    (2.605, 0.614, (1.5346, 55.69)),
    (36690810.0, 0.049, None),  # 5
    (0.876, 0.509, (1.5346, 55.69)),
    (-0.868, 0.05, None),
    (1.147, 0.25, (1.67, 19.39)),
    (0.458, 0.23, None),
    (INF, 0.61, (1.5168, 64.17)),  # 10
    (INF, 0.098, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (329.71, 1.9178e+00, -8.4887e+00, 6.5423e+01, -5.1123e+02, 3.2804e+03, -1.4104e+04, 3.6713e+04, -5.1693e+04, 3.0059e+04),
    3: (5.8712, 3.5456e+00, -4.7637e+01, 1.4443e+03, -3.1037e+04, 4.5099e+05, -4.1743e+06, 2.3263e+07, -7.0486e+07, 8.8943e+07),
    4: (-4.6678, 1.1475e-01, 3.7821e-01, -2.7644e+02, 7.5441e+03, -1.012e+05, 8.039e+05, -3.949e+06, 1.1305e+07, -1.4431e+07),
    5: (199.41, -4.7264e+00, 3.2884e+01, -2.29e+02, 1.237e+03, -4.7369e+03, 1.2082e+04, -1.974e+04, 1.884e+04, -7.5443e+03),
    6: (-18.017, -2.3246e-01, -1.0199e+00, 1.4055e+01, -6.664e+01, 2.1406e+02, -5.0027e+02, 6.6328e+02, -4.3142e+02, 1.4607e+02),
    7: (-0.33852, 1.9899e+00, -1.799e+01, 1.103e+02, -4.2798e+02, 1.169e+03, -2.2694e+03, 2.8842e+03, -2.1171e+03, 6.951e+02),
    8: (-21.326, -2.6402e-02, -2.6822e+01, 2.1452e+02, -9.8951e+02, 2.9957e+03, -6.062e+03, 7.854e+03, -5.808e+03, 1.8424e+03),
    9: (-1.1037, -4.2477e+00, 1.5783e+01, -4.8141e+01, 1.136e+02, -1.9871e+02, 2.453e+02, -1.9979e+02, 9.5575e+01, -2.019e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467373B2/embodiment-3")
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
