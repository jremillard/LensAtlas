"""US9229195B2/example-5: miniature camera lens, 5 elements, 2.86 mm, f/2.42. Optiland 0.7.1.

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
    (INF, 0.02, None),  # 1: stop
    (3.822, 0.577, (1.544, 55.57)),
    (-1.57, 0.02, None),
    (5.263, 0.27, (1.635, 23.91)),
    (1.664, 0.506, None),  # 5
    (-1.469, 0.527, (1.544, 55.57)),
    (-0.955, 0.02, None),
    (2.3, 0.29, (1.544, 55.57)),
    (2.22, 0.197, None),
    (2.782, 0.407, (1.544, 55.57)),  # 10
    (1.166, 0.337, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.594, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.216e-01, -4.832e-01, 8.908e-01, -1.474e+00, 0.0, 0.0, 0.0),
    3: (-13.99, -5.117e-01, 6.659e-01, -1.382e+00, 1.725e+00, -1.157e+00, 0.0, 0.0),
    4: (0.0, -7.483e-02, -5.771e-02, 3.084e-01, -1.671e-01, 0.0, 0.0, 0.0),
    5: (-1.921, -2.646e-02, 5.2e-02, -7.917e-02, 1.337e-01, -6.729e-02, 0.0, 0.0),
    6: (0.003687, 1.899e-01, -1.164e-01, 4.195e-01, -1.945e-01, -2.092e-01, 2.255e-01, -6.184e-02),
    7: (-5.985, -5.739e-01, 1.013e+00, -1.26e+00, 1.186e+00, -5.615e-01, 9.72e-02, 0.0),
    8: (-0.5732, -2.474e-01, 1.177e-01, -2.741e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.478e-01, 4.218e-02, -7.774e-03, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.049e-01, 9.023e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-3.553, -1.304e-01, 7.89e-02, -4.562e-02, 1.791e-02, -4.406e-03, 5.958e-04, -3.346e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9229195B2/example-5")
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
