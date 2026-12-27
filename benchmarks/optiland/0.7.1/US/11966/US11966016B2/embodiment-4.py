"""US11966016B2/embodiment-4: wide-angle lens, 6 elements, 1.551 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.551 / 2.4
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.934, None),  # 1: stop
    (-6.344, 0.238, (1.5444, 55.82)),
    (1.239, 0.658, None),
    (2.025, 0.69, (1.5444, 55.82)),
    (-1.259, 0.176, None),  # 5
    (45.714, 0.308, (1.64, 23.54)),
    (2.383, 0.12, None),
    (-8.567, 0.761, (1.5444, 55.82)),
    (-0.814, 0.198, None),
    (-2.043, 0.522, (1.5444, 55.82)),  # 10
    (-1.224, 0.01, None),
    (2.766, 0.275, (1.64, 23.54)),
    (0.79, 0.656, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.214, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (34.621, 9.8954e-01, -2.4179e+00, 4.8598e+00, -6.8541e+00, 6.194e+00, -3.2248e+00, 7.4025e-01),
    3: (1.659, 1.1727e+00, 4.0216e-01, -2.3181e+01, 1.4889e+02, -4.5912e+02, 7.2543e+02, -4.8832e+02),
    4: (-7.0445, 2.685e-02, 8.8749e-01, -1.9748e+01, 1.7221e+02, -9.4308e+02, 2.7578e+03, -3.4886e+03),
    5: (-13.258, -1.0856e+00, 1.7529e+00, -3.6025e+00, -3.1203e+00, 2.6892e+01, -5.1713e+01, 2.5116e+01),
    6: (200.0, -6.0059e-01, -7.1319e-01, 2.3476e+00, -6.4619e+00, 6.3434e+00, -7.7516e+00, 1.0698e+01),
    7: (-19.871, 1.4654e-01, -1.93e+00, 7.4112e+00, -1.5992e+01, 1.9912e+01, -1.3497e+01, 3.8959e+00),
    8: (19.547, 5.6129e-01, -2.1336e+00, 6.472e+00, -1.1444e+01, 1.1625e+01, -6.346e+00, 1.4419e+00),
    9: (-4.8097, 2.9533e-01, -1.6758e+00, 3.5831e+00, -4.7969e+00, 4.4581e+00, -2.4292e+00, 5.4897e-01),
    10: (-40.956, 1.0029e+00, -3.2567e+00, 5.9154e+00, -7.3568e+00, 5.8776e+00, -2.6868e+00, 5.3028e-01),
    11: (-0.96573, 1.2649e+00, -4.2018e+00, 7.4194e+00, -8.1444e+00, 5.5197e+00, -2.1252e+00, 3.5724e-01),
    12: (-2.0337, 3.3337e-02, -2.4109e+00, 4.9966e+00, -5.0882e+00, 2.9152e+00, -9.0534e-01, 1.195e-01),
    13: (-1.4224, -7.9608e-01, 8.1215e-01, -5.1489e-01, 2.1033e-01, -5.3805e-02, 7.8155e-03, -4.922e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11966016B2/embodiment-4")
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
