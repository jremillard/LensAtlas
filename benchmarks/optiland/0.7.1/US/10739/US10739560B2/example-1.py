"""US10739560B2/example-1: wide-angle lens, 5 elements, 2.71 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.71 / 1.82
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.4368, (1.5443, 55.865)),  # 1
    (INF, 0.02, None),
    (1.1789, 0.2986, (1.6607, 20.365)),
    (1.0798, 0.2649, None),
    (INF, 0.0465, None),  # 5: stop
    (3.6614, 0.6661, (1.5348, 55.664)),
    (-2.0997, 0.3862, None),
    (-1.0976, 0.25, (1.6607, 20.365)),
    (-1.7223, 0.0207, None),
    (-1.2441, 0.4136, (1.5443, 55.865)),  # 10
    (-1.4549, 0.02, None),
    (1.0336, 0.857, (1.5348, 55.664)),
    (1.2701, 0.4, None),
    (INF, 0.21, (1.5168, 64.198)),
    (INF, 0.629, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 1.797726e-01, -1.492221e-01, 1.417201e-01, -7.913961e-02, 1.599723e-02, 5.999273e-03, -2.750486e-03),
    2: (-1.0, 1.723351e-01, -3.832891e-02, -1.435741e-01, 2.607346e-01, -1.942422e-01, 5.797865e-02, -4.807202e-03),
    3: (0.0, -2.68104e-01, 2.909194e-01, -9.814161e-01, 1.506531e+00, -1.505163e+00, 9.761256e-01, -2.854355e-01),
    4: (0.0, -3.850807e-01, 1.180462e+00, -6.690402e+00, 2.407548e+01, -5.106573e+01, 5.722652e+01, -2.384692e+01),
    6: (0.0, -2.036931e-02, 5.557822e-02, -1.003922e+00, 4.352207e+00, -1.063761e+01, 1.291587e+01, -5.838213e+00),
    7: (1.40317, -1.627902e-01, 3.293751e-02, -1.29459e-01, -7.001897e-01, 2.325505e+00, -2.743487e+00, 1.203458e+00),
    8: (0.0, -1.075862e+00, 4.177164e+00, -1.128232e+01, 2.112385e+01, -2.313308e+01, 1.371548e+01, -3.419862e+00),
    9: (-13.02504, -8.592702e-01, 2.769483e+00, -6.805663e+00, 1.025397e+01, -8.726281e+00, 3.93366e+00, -7.362971e-01),
    10: (0.0, 1.314801e+00, -3.027174e+00, 4.844819e+00, -5.460944e+00, 4.083692e+00, -1.77614e+00, 3.400999e-01),
    11: (0.0, 9.599146e-02, -6.713019e-02, 2.417825e-01, -4.299786e-01, 3.698411e-01, -1.488675e-01, 2.357099e-02),
    12: (-7.061867, -1.316273e-01, 6.960129e-03, 4.14565e-02, -2.578706e-02, 7.259932e-03, -1.012093e-03, 5.640213e-05),
    13: (-0.7737889, -2.690929e-01, 1.201489e-01, -4.605633e-02, 1.218458e-02, -2.084441e-03, 2.024134e-04, -8.444662e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10739560B2/example-1")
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
