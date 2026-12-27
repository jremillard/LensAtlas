"""US12124005B2/example-8: miniature camera lens, 5 elements, 6.16 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.16 / 2.4
HALF_FIELD = 20.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.5433, 0.9865, (1.544, 56.44)),  # 1
    (26.2273, 0.1562, None),
    (3.9384, 0.205, (1.671, 19.24)),
    (1.793, 0.3034, None),
    (2.9661, 0.222, (1.535, 55.69)),  # 5
    (2.4571, 0.1853, None),
    (INF, 1.4554, None),  # 7: stop
    (-3.3948, 0.25, (1.544, 56.44)),
    (48.3883, 0.11, None),
    (-8.5274, 0.5616, (1.671, 19.24)),  # 10
    (-5.1648, 0.5995, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.1033, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.03740362, -3.027004e-03, -6.77184e-03, 1.819047e-02, -3.0678e-02, 2.407737e-02, -3.446986e-03, -8.479044e-03, 6.12637e-03, -1.37507e-03),
    2: (0.0, -8.683765e-02, 3.5445e-01, -7.384233e-01, 1.191767e+00, -1.434288e+00, 1.189132e+00, -6.330174e-01, 1.923617e-01, -2.515384e-02),
    3: (6.202064, -3.433562e-01, 1.065316e+00, -1.753914e+00, 2.46301e+00, -3.916029e+00, 5.483634e+00, -5.073583e+00, 2.584982e+00, -5.429041e-01),
    4: (2.028706, -3.634562e-01, 1.128413e+00, -2.069793e+00, 7.248155e+00, -2.886346e+01, 6.877776e+01, -9.215604e+01, 6.443952e+01, -1.822291e+01),
    5: (6.382751, 4.081874e-02, 7.21788e-03, 5.238054e+00, -3.939652e+01, 1.57397e+02, -3.788016e+02, 5.449649e+02, -4.335976e+02, 1.4728e+02),
    6: (5.218281, 1.238885e-01, 2.123151e-01, 2.118245e+00, -3.604762e+01, 2.554594e+02, -9.915429e+02, 2.170155e+03, -2.516943e+03, 1.203568e+03),
    8: (2.0, -1.410011e-01, -1.202707e-01, 2.105413e-01, 2.920395e-01, -1.063156e+00, 1.262473e+00, -7.720182e-01, 2.436273e-01, -3.129373e-02),
    9: (0.0, -1.139657e-01, -2.873822e-02, 1.01864e-01, -5.750119e-02, -2.023223e-02, 3.089464e-02, -9.243522e-03, 1.657277e-05, 2.562846e-04),
    10: (-50.0, -1.817329e-02, 1.398102e-01, -2.096687e-01, 1.820899e-01, -1.079765e-01, 4.300993e-02, -1.075678e-02, 1.511579e-03, -9.084631e-05),
    11: (-50.626, -8.207023e-02, 1.09399e-01, -6.967475e-02, 2.457426e-02, -5.512242e-03, 8.417838e-04, -8.932231e-05, 8.415414e-06, -7.083819e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12124005B2/example-8")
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
