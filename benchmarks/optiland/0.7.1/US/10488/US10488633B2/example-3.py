"""US10488633B2/example-3: miniature camera lens, 5 elements, 7.101 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -32.46033
STOP = 1
EPD = 7.101 / 2.4
HALF_FIELD = 38.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (3.24518, 1.32416, (1.535, 55.73)),
    (-16.18366, 0.1, None),
    (-17.5247, 0.6, (1.6397, 23.52)),
    (9.48933, 0.40329, None),  # 5
    (36.27256, 1.09543, (1.535, 55.73)),
    (448.54174, 0.64984, None),
    (4.32994, 1.00984, (1.535, 55.73)),
    (4.17204, 0.97554, None),
    (6.99096, 1.51991, (1.535, 55.73)),  # 10
    (5.03712, 0.24904, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.6779, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -3.190306e-03, -8.734789e-04, -4.006341e-04, 5.406107e-05, -3.323754e-05, 0.0),
    3: (0.0, -8.88136e-03, -2.713028e-03, 1.810032e-03, -6.435194e-04, 6.024266e-05, 0.0),
    4: (0.0, 4.420451e-03, -6.041313e-04, 1.610821e-03, -3.174168e-04, 0.0, 0.0),
    5: (0.0, 8.598132e-03, 2.17834e-03, -3.110514e-04, 3.38668e-04, -3.255405e-05, 0.0),
    6: (0.0, -1.186747e-02, 1.115319e-03, 4.477797e-05, -2.651464e-04, 1.114649e-04, 0.0),
    7: (42915.618794, -1.971404e-02, 4.067804e-03, -8.099559e-04, 7.672372e-05, 2.816204e-06, 0.0),
    8: (0.0, -2.6378e-02, 3.032531e-03, -3.215881e-04, 5.048892e-06, 7.033046e-07, 0.0),
    9: (-0.766243, -2.231013e-02, 3.009574e-03, -2.938002e-04, 1.738836e-05, -5.002018e-07, 4.170065e-09),
    10: (0.0, -2.147054e-02, 8.977322e-04, 3.041425e-05, -1.96042e-06, 8.202088e-09, -8.301703e-11),
    11: (0.0, -1.451709e-02, 7.214662e-04, -2.324613e-05, -2.796618e-08, 5.138298e-09, 9.081993e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10488633B2/example-3")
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
lens.surfaces.add(index=len(ROWS) + 1, radius=IMAGE_RADIUS)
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
