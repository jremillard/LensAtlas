"""US10761296B2/example-1: miniature camera lens, 4 elements, 4.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.3 / 2.8
HALF_FIELD = 37.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, None),  # 1: stop
    (-5.9456, 0.6355, (1.544, 55.57)),
    (-1.9325, 0.7677, None),
    (-10.0578, 0.5982, (1.65, 21.54)),
    (7.5808, 0.1471, None),  # 5
    (-5.7428, 2.5942, (1.535, 55.66)),
    (-1.4113, 0.05, None),
    (2.162, 0.7895, (1.65, 21.54)),
    (1.1077, 1.3, None),
    (INF, 0.665, (1.517, 64.17)),  # 10
    (INF, 0.6273, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -7.425817e-02, -6.151775e-02, -3.902822e-02, 3.493176e-01, -7.208485e-01, 4.370831e-01),
    3: (0.03973568, -6.541126e-02, -6.988512e-03, 1.208546e-03, 2.589828e-03, -2.811625e-02, 1.448336e-02),
    4: (0.0, -1.234928e-01, 3.617031e-02, 4.814081e-04, -4.439204e-04, -1.267462e-03, 3.280395e-04),
    5: (5.534241, -7.81703e-02, 2.680906e-02, -6.571213e-03, 1.915016e-03, -4.090292e-04, 2.632294e-05),
    6: (0.0, 4.301271e-02, -2.677901e-02, 1.110481e-02, -2.317089e-03, 2.334286e-04, -1.303587e-05),
    7: (-0.917234, 4.351251e-02, -1.240947e-02, 2.186816e-03, -1.719243e-04, -1.061003e-05, 1.837264e-06),
    8: (-6.75115, -1.75795e-03, -5.110627e-03, 9.83867e-04, -7.849622e-05, -9.250147e-07, 1.311922e-07),
    9: (-3.36705, -1.883674e-02, 1.65048e-03, -1.167193e-05, -1.49983e-05, 9.968423e-07, -1.327252e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10761296B2/example-1")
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
