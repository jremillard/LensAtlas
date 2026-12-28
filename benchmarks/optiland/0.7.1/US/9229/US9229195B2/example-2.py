"""US9229195B2/example-2: miniature camera lens, 5 elements, 2.86 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.42
HALF_FIELD = 44.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.021, None),  # 1: stop
    (5.417, 0.742, (1.544, 55.57)),
    (-1.269, 0.025, None),
    (7.599, 0.28, (1.635, 23.91)),
    (1.661, 0.558, None),  # 5
    (-1.484, 0.644, (1.544, 55.57)),
    (-0.865, 0.025, None),
    (3.261, 0.315, (1.535, 56.16)),
    (4.254, 0.062, None),
    (7.279, 0.41, (1.535, 56.16)),  # 10
    (1.2087, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.683, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.441e-02, -6.054e-01, 1.635e+00, -2.117e+00, 0.0, 0.0, 0.0),
    3: (-10.9, -4.927e-01, 7.384e-01, -1.369e+00, 1.826e+00, -1.176e+00, 0.0, 0.0),
    4: (0.0, -1.1e-01, -5.458e-02, 3.684e-01, -2.901e-01, 4.037e-02, 0.0, 0.0),
    5: (-9.511, 3.777e-03, 5.149e-02, -1.095e-01, 1.176e-01, -4.986e-02, -6.136e-03, 0.0),
    6: (0.2626, 1.06e-01, -1.048e-01, 4.312e-01, -1.929e-01, -2.099e-01, 2.244e-01, -6.216e-02),
    7: (-4.52, -5.86e-01, 9.733e-01, -1.273e+00, 1.186e+00, -5.592e-01, 1.028e-01, 0.0),
    8: (-3.711, -2.448e-01, 1.326e-01, -3.061e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.228e-01, 4.712e-02, -7.851e-03, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -4.596e-02, 3.492e-03, 9.269e-06, 0.0, 0.0, 0.0, 0.0),
    11: (-4.851, -1.185e-01, 7.877e-02, -4.543e-02, 1.781e-02, -4.399e-03, 5.91e-04, -3.239e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9229195B2/example-2")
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
