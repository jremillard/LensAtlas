"""US12253653B2/embodiment-2: miniature camera lens, 4 elements, 2.256 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.256 / 2.2
HALF_FIELD = 44.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.196, None),  # 1: stop
    (1.003, 0.631, (1.67, 19.39)),
    (0.566, 0.524, None),
    (1.671, 1.79, (1.5444, 55.82)),
    (1.367, 0.023, None),  # 5
    (1.083, 0.539, (1.5444, 55.82)),
    (-0.764, 0.026, None),
    (0.541, 0.125, (1.67, 19.39)),
    (0.359, 0.443, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.806, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-6.3524, 5.1697e-01, 2.4206e-01, -6.328e+00, 3.1178e+01, -8.6828e+01, 1.4845e+02, -1.5278e+02, 8.6623e+01, -2.0755e+01),
    3: (-7.8466, 3.346e+00, -1.362e+01, 6.908e+01, -6.1958e+02, 5.4398e+03, -2.8227e+04, 8.0662e+04, -1.1761e+05, 6.7436e+04),
    4: (-20.258, 4.5523e-01, -3.1855e+00, 1.0752e+02, -1.9454e+03, 1.9289e+04, -1.12e+05, 3.8078e+05, -7.0291e+05, 5.4419e+05),
    5: (-49.92, 2.2266e-01, -4.8556e+00, 1.7086e+01, -3.7256e+01, 5.4714e+01, -5.3668e+01, 3.3824e+01, -1.2461e+01, 2.0612e+00),
    6: (-7.743, 5.4243e-01, -2.9982e+00, 9.4267e+00, -1.926e+01, 2.5141e+01, -2.1139e+01, 1.105e+01, -3.2582e+00, 4.1628e-01),
    7: (-9.9378, 8.54e-01, -1.6727e+00, 3.4969e+00, -6.1315e+00, 6.987e+00, -5.0527e+00, 2.2354e+00, -5.4889e-01, 5.6979e-02),
    8: (-20.891, 2.1718e-01, -1.113e+00, 1.9969e+00, -2.4915e+00, 2.3095e+00, -1.504e+00, 5.8994e-01, -1.2019e-01, 1.0138e-02),
    9: (-9.5803, -4.7307e-02, -2.6527e-01, 4.132e-01, -3.6344e-01, 1.8931e-01, -6.1961e-02, 1.229e-02, -1.339e-03, 1.2406e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12253653B2/embodiment-2")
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
