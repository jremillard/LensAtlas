"""US12222581B2/example-3: miniature camera lens, 5 elements, 3.71 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.71 / 2
HALF_FIELD = 39.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.36, None),  # 1: stop
    (1.2567, 0.6029, (1.535, 55.69)),
    (6.5407, 0.055, None),
    (8.5569, 0.2, (1.661, 20.37)),
    (2.9202, 0.3516, None),  # 5
    (-29.7105, 0.35, (1.614, 25.59)),
    (-22.9016, 0.4323, None),
    (-8.2205, 0.4827, (1.535, 55.69)),
    (-1.4407, 0.2437, None),
    (-7.4351, 0.4901, (1.535, 55.69)),  # 10
    (1.4587, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5725, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.6668214, 1.989012e-02, 1.978578e-01, -7.201051e-01, 1.604464e+00, -2.031517e+00, 1.390359e+00, -4.460032e-01, 0.0, 0.0),
    3: (-5.114133, -4.179678e-02, -1.140865e+00, 6.466479e+00, -1.686523e+01, 2.38986e+01, -1.796195e+01, 5.594201e+00, 0.0, 0.0),
    4: (-14.89161, -8.472497e-02, -8.944283e-01, 6.951172e+00, -1.998679e+01, 3.042297e+01, -2.424807e+01, 8.029214e+00, 0.0, 0.0),
    5: (4.608653, -1.169848e-02, -3.047677e-01, 3.96571e+00, -1.34187e+01, 2.426961e+01, -2.271808e+01, 9.133377e+00, 0.0, 0.0),
    6: (-34.88642, -1.763371e-01, -1.238215e-01, 7.063517e-01, -2.067942e+00, 3.518877e+00, -3.284861e+00, 1.418944e+00, 0.0, 0.0),
    7: (-9.083439, -1.602831e-01, 1.399731e-01, -6.647682e-01, 1.653086e+00, -2.212561e+00, 1.573961e+00, -4.364162e-01, 0.0, 0.0),
    8: (-90.0, 3.818288e-02, -2.430883e-01, 1.451299e-01, 2.316909e-01, -5.846337e-01, 5.271569e-01, -2.345443e-01, 5.14946e-02, -4.465142e-03),
    9: (-5.584872, -3.645676e-02, -9.759621e-02, 1.363715e-01, -6.054163e-02, 2.287392e-02, -1.700597e-02, 8.514921e-03, -1.968887e-03, 1.696616e-04),
    10: (3.396063, -2.857302e-01, 9.306931e-02, 1.064962e-01, -9.939096e-02, 3.743477e-02, -7.643593e-03, 8.597623e-04, -4.71646e-05, 8.158509e-07),
    11: (-8.683961, -1.803096e-01, 1.293231e-01, -7.210428e-02, 2.987608e-02, -9.067645e-03, 1.912119e-03, -2.605355e-04, 2.03655e-05, -6.854058e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12222581B2/example-3")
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
