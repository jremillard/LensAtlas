"""US9134506B2/example-5: miniature camera lens, 5 elements, 3.19 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.19 / 2.5
HALF_FIELD = 42.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.268, 0.449, (1.544, 55.6)),
    (-6.854, 0.057, None),
    (-2.63, 0.249, (1.638, 23.3)),
    (-116.817, 0.179, None),  # 5
    (6.204, 0.35, (1.535, 56.1)),
    (4.962, 0.267, None),
    (-2.044, 0.394, (1.544, 55.6)),
    (-0.864, 0.422, None),
    (-3.708, 0.253, (1.525, 56)),  # 10
    (1.228, 0.2, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.621, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.152, 3.501e-03, -1.634e-01, -2.811e-01, -3.914e-01, 0.0, 0.0, 0.0),
    3: (0.0, -1.286e-01, -5.334e-02, 1.076e-01, -1.282e+00, 1.649e+00, 0.0, 0.0),
    4: (0.0, 3.21e-01, 3.858e-01, -3.596e-01, -1.138e+00, 3.001e+00, 0.0, 0.0),
    5: (0.0, 3.452e-01, 3.284e-01, -4.639e-01, 2.984e-01, 1.845e+00, -2.935e+00, 0.0),
    6: (0.0, -3.907e-01, 1.093e-01, 1.397e-02, -2.988e-01, 9.038e-01, 1.39e+00, -5.985e+00),
    7: (-0.7049, -1.959e-01, -1.69e-01, 4.515e-02, -8.626e-02, 8.308e-02, 9.941e-02, -6.472e-02),
    8: (-15.43, 1.193e-01, -1.676e-01, -1.222e-01, 9.159e-03, -4.53e-02, 2.323e-02, 0.0),
    9: (-3.578, 8.147e-03, 1.584e-01, -1.794e-01, 8.399e-02, -1.299e-02, -1.241e-03, 0.0),
    10: (0.0, -2.145e-01, 7.398e-02, 4.527e-04, 1.37e-04, -3.469e-04, -9.85e-05, 0.0),
    11: (-12.67, -1.835e-01, 9.032e-02, -2.976e-02, 4.709e-03, -3.381e-04, 3.175e-05, -1.132e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9134506B2/example-5")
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
