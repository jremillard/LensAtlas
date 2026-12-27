"""US10739560B2/example-2: wide-angle lens, 6 elements, 2.69 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.69 / 1.82
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.4766, (1.6142, 25.577)),  # 1
    (-5.9956, 0.02, None),
    (1.3052, 0.25, (1.6607, 20.365)),
    (0.9812, 0.2541, None),
    (INF, 0.0723, None),  # 5: stop
    (3.4491, 0.6337, (1.5348, 55.664)),
    (-1.8585, 0.3975, None),
    (-1.0736, 0.3, (1.6607, 20.365)),
    (-2.0263, 0.0202, None),
    (-1.2985, 0.3791, (1.5443, 55.865)),  # 10
    (-1.4836, 0.02, None),
    (1.0082, 0.8803, (1.5348, 55.664)),
    (1.2991, 0.4, None),
    (INF, 0.21, (1.5168, 64.198)),
    (INF, 0.6087, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 1.432259e-01, -1.211465e-01, 1.379664e-01, -1.146546e-01, 6.153994e-02, -1.798073e-02, 2.102694e-03),
    2: (-1.0, 3.347359e-01, -5.383549e-01, 8.140234e-01, -8.981354e-01, 6.590858e-01, -2.85658e-01, 5.431178e-02),
    3: (0.0, -2.462888e-01, 2.477404e-01, -1.48375e+00, 3.557731e+00, -4.626762e+00, 3.253411e+00, -9.439993e-01),
    4: (0.0, -6.479659e-01, 1.831641e+00, -8.919506e+00, 2.855813e+01, -5.386613e+01, 5.308414e+01, -1.834716e+01),
    6: (0.0, -1.322072e-02, -1.46835e-01, 9.895538e-01, -5.773549e+00, 1.571873e+01, -2.166088e+01, 1.232131e+01),
    7: (0.6586469, -1.806816e-01, 2.835688e-01, -1.671818e+00, 4.52165e+00, -7.306848e+00, 6.116149e+00, -1.941399e+00),
    8: (0.0, -8.379216e-01, 2.659732e+00, -5.943567e+00, 9.826717e+00, -8.956667e+00, 4.30854e+00, -8.792719e-01),
    9: (-12.99367, -9.04288e-01, 2.958174e+00, -6.929414e+00, 9.493128e+00, -7.319193e+00, 3.061849e+00, -5.492515e-01),
    10: (0.0, 9.533473e-01, -1.479618e+00, 1.663691e+00, -1.514714e+00, 9.62016e-01, -3.480073e-01, 5.842055e-02),
    11: (0.0, -1.865154e-02, 2.458213e-01, 1.979642e-01, -7.831807e-01, 7.078698e-01, -2.717305e-01, 3.943808e-02),
    12: (-8.268465, -1.692933e-01, 9.944472e-02, -4.301596e-02, 1.368863e-02, -2.794975e-03, 3.179394e-04, -1.5116e-05),
    13: (-0.7602346, -2.719961e-01, 1.247516e-01, -4.762595e-02, 1.1999e-02, -1.907234e-03, 1.722042e-04, -6.801414e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10739560B2/example-2")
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
