"""US11733493B2/embodiment-1: miniature camera lens, 5 elements, 3.245 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.245 / 2.4
HALF_FIELD = 44.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.106, None),  # 1: stop
    (1.634, 0.523, (1.5444, 55.82)),
    (71.404, 0.034, None),
    (52.044, 0.26, (1.661, 20.53)),
    (3.298, 0.23, None),  # 5
    (6.468, 0.392, (1.5444, 55.82)),
    (9.001, 0.432, None),
    (-25.512, 0.666, (1.5346, 55.69)),
    (-0.984, 0.204, None),
    (9.104, 0.44, (1.5346, 55.69)),  # 10
    (0.819, 0.39, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.515, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.8092, 5.9187e-02, 5.226e-01, -1.077e+01, 9.0365e+01, -4.2605e+02, 1.2137e+03, -2.0802e+03, 1.9767e+03, -8.0003e+02),
    3: (-28376.0, -9.5887e-02, -9.0582e-02, 7.9878e+00, -7.5384e+01, 3.4288e+02, -8.9152e+02, 1.3533e+03, -1.1159e+03, 3.8496e+02),
    4: (-45034.0, -9.2755e-02, 6.6466e-01, 1.0565e-02, -2.1363e+01, 1.1902e+02, -3.1951e+02, 4.748e+02, -3.7339e+02, 1.2081e+02),
    5: (-1.8508, 5.1259e-02, -9.2961e-01, 8.9564e+00, -4.04e+01, 1.0535e+02, -1.6604e+02, 1.5554e+02, -7.9074e+01, 1.6611e+01),
    6: (-255.66, -6.2541e-02, -1.2845e+00, 1.0526e+01, -4.8493e+01, 1.3584e+02, -2.3531e+02, 2.45e+02, -1.401e+02, 3.378e+01),
    7: (35.743, -1.8637e-01, 1.8956e-01, -1.2095e+00, 4.3685e+00, -9.3763e+00, 1.2284e+01, -9.6823e+00, 4.2135e+00, -7.7033e-01),
    8: (256.79, 8.1917e-02, 9.068e-03, -3.5136e-01, 6.0023e-01, -5.0862e-01, 2.4178e-01, -6.2936e-02, 7.5642e-03, -1.9824e-04),
    9: (-4.7578, 2.256e-02, 8.0566e-02, -3.2161e-01, 4.027e-01, -2.4658e-01, 8.4021e-02, -1.6236e-02, 1.6497e-03, -6.708e-05),
    10: (-40.595, -4.4732e-02, -2.2282e-01, 2.2657e-01, -1.0158e-01, 2.6351e-02, -4.2259e-03, 4.1505e-04, -2.2952e-05, 5.4819e-07),
    11: (-4.2682, -1.2113e-01, 5.2228e-02, -1.5661e-02, 3.2314e-03, -4.6332e-04, 4.56e-05, -3.3683e-06, 2.15e-07, -8.1146e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11733493B2/embodiment-1")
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
