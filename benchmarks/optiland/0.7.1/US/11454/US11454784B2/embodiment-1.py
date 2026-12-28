"""US11454784B2/embodiment-1: miniature camera lens, 4 elements, 2.56 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.56 / 2.06
HALF_FIELD = 41.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.062, 0.449, (1.5444, 55.82)),
    (3.029, 0.285, None),
    (-5.964, 0.232, (1.661, 20.53)),
    (-106.385, 0.14, None),  # 5
    (-2.043, 0.453, (1.5444, 55.82)),
    (-0.981, 0.379, None),
    (1.284, 0.308, (1.5444, 55.82)),
    (0.686, 0.498, None),
    (INF, 0.11, (1.5168, 64.17)),  # 10
    (INF, 0.294, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.9461, 7.854e-01, -1.3971e+00, 1.7221e+00, 5.6911e+00, -3.4655e+01, 7.3425e+01, -6.1863e+01),
    3: (6.46, -7.0205e-02, -3.3203e-01, 1.6866e+00, -1.4256e+01, 4.761e+01, -8.3749e+01, 5.0389e+01),
    4: (73.396, -4.8255e-01, 2.421e-01, -6.8479e+00, 3.8148e+01, -1.3596e+02, 2.7557e+02, -2.2391e+02),
    5: (-349.98, -1.8818e-01, -4.6969e-01, 3.2073e+00, -1.4984e+01, 3.8529e+01, -4.7019e+01, 2.5437e+01),
    6: (-2.081, 1.0558e-01, -9.6656e-01, 6.8868e+00, -2.0854e+01, 3.3888e+01, -2.8692e+01, 9.8379e+00),
    7: (-0.68454, -2.408e-01, 1.4342e+00, -4.4039e+00, 1.0248e+01, -1.2116e+01, 6.7669e+00, -1.4477e+00),
    8: (-15.426, -7.5518e-01, 9.4451e-01, -7.3073e-01, 3.6154e-01, -1.0655e-01, 1.6814e-02, -1.0832e-03),
    9: (-5.2513, -3.9139e-01, 4.0458e-01, -2.8943e-01, 1.3161e-01, -3.6792e-02, 5.5507e-03, -3.2984e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11454784B2/embodiment-1")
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
