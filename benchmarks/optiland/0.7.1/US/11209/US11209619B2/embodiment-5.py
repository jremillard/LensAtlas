"""US11209619B2/embodiment-5: miniature camera lens, 3 elements, 2.31 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.31 / 2.2
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (1.153, 0.496, (1.5446, 56.04)),
    (11.663, 0.323, None),
    (-0.889, 0.192, (1.6614, 20.41)),
    (-1.28, 0.328, None),  # 5
    (1.084, 0.638, (1.5352, 56.12)),
    (1.323, 0.584, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7453, 4.0842e-01, -8.9399e+00, 1.0295e+02, -6.4754e+02, 2.2604e+03, -4.1784e+03, 3.1972e+03),
    3: (-999.96, -8.8944e-01, 1.2124e+01, -1.5372e+02, 1.1126e+03, -4.7841e+03, 1.127e+04, -1.1101e+04),
    4: (0.54854, -2.7589e+00, 3.1901e+01, -2.5834e+02, 1.4282e+03, -4.4336e+03, 7.3175e+03, -5.2542e+03),
    5: (-0.16937, -1.8643e+00, 9.3025e+00, -1.0826e+01, -1.1677e+02, 7.9707e+02, -1.8339e+03, 1.4512e+03),
    6: (-9.1243, -2.7357e-01, 4.5155e-02, 3.1679e-01, -3.3337e-01, 1.1781e-01, -5.5969e-03, -3.0688e-03),
    7: (-0.86872, -4.051e-01, 1.2962e-01, 1.4289e-01, -2.4949e-01, 1.6279e-01, -5.1094e-02, 6.2502e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209619B2/embodiment-5")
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
