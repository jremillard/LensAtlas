"""US11391920B2/embodiment-2: miniature camera lens, 6 elements, 3.463 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.463 / 1.8
HALF_FIELD = 41.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.113, None),  # 1: stop
    (2.168, 0.281, (1.5445, 55.99)),
    (2.635, 0.129, None),
    (-57.064, 0.22, (1.6614, 20.41)),
    (4.697, 0.06, None),  # 5
    (1.328, 0.571, (1.5445, 55.99)),
    (6.957, 0.3, None),
    (5.708, 0.25, (1.6355, 23.97)),
    (3.319, 0.517, None),
    (-6.528, 0.66, (1.5445, 55.99)),  # 10
    (-1.778, 0.206, None),
    (1.572, 0.609, (1.5352, 56.12)),
    (0.91, 0.555, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.43, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.3378, -1.989e-02, -8.4676e-02, 4.7939e-02, -2.8118e-02, 0.0, 0.0, 0.0),
    3: (-7.9472, 6.4458e-02, -3.8694e-01, 2.6617e-01, -6.7476e-02, 0.0, 0.0, 0.0),
    4: (-90.0, 1.369e-01, -5.4978e-01, 6.825e-01, -3.936e-01, 8.852e-02, 0.0, 0.0),
    5: (-1.4371, -1.5978e-01, -7.2491e-02, 3.5243e-01, -3.2298e-01, 9.4297e-02, 0.0, 0.0),
    6: (-0.025744, -2.9908e-01, 3.4713e-01, -3.9185e-01, 2.322e-01, -6.6147e-02, 0.0, 0.0),
    7: (18.781, 6.9195e-03, -3.1073e-02, 4.8876e-02, -1.7459e-01, 1.8479e-01, -6.5772e-02, 0.0),
    8: (18.125, -2.2532e-01, -9.4434e-03, 1.4099e-01, -2.3795e-01, 2.3711e-01, -8.5457e-02, 0.0),
    9: (1.5996, -1.475e-01, -1.0402e-01, 3.7719e-01, -5.309e-01, 4.3947e-01, -1.8538e-01, 3.0114e-02),
    10: (-36.783, 7.0395e-02, -1.2765e-01, 1.0503e-01, -6.66e-02, 1.9199e-02, -1.6054e-03, 0.0),
    11: (-1.7022, -1.0384e-01, 2.7365e-01, -3.9822e-01, 3.3967e-01, -1.7251e-01, 4.6917e-02, -5.1322e-03),
    12: (-12.151, -1.0487e-01, 2.0298e-02, -5.3764e-04, 8.0256e-04, -4.1542e-04, 6.6419e-05, -3.6105e-06),
    13: (-3.6006, -7.6203e-02, 2.9088e-02, -7.9657e-03, 1.4647e-03, -1.7308e-04, 1.1879e-05, -3.5854e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11391920B2/embodiment-2")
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
