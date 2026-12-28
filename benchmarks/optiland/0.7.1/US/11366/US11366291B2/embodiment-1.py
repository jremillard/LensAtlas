"""US11366291B2/embodiment-1: miniature camera lens, 3 elements, 2.162 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.162 / 2.44
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.044, None),  # 1: stop
    (1.196, 0.491, (1.5444, 55.82)),
    (-3.235, 0.261, None),
    (-0.665, 0.231, (1.6449, 22.54)),
    (-1.92, 0.21, None),  # 5
    (0.823, 0.793, (1.5444, 55.82)),
    (1.373, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.372, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.41202, -5.6227e-02, -1.1051e+01, 3.0868e+02, -5.0421e+03, 4.8672e+04, -2.8888e+05, 1.04e+06, -2.103e+06, 1.8518e+06),
    3: (-0.81263, -1.0048e+00, -3.6961e+00, 1.5157e+02, -2.5252e+03, 2.2595e+04, -1.2045e+05, 3.8885e+05, -7.0764e+05, 5.578e+05),
    4: (0.243, -3.3547e+00, 3.2317e+01, -7.3646e+01, -1.9985e+03, 3.3393e+04, -2.4104e+05, 9.4445e+05, -1.9697e+06, 1.724e+06),
    5: (5.165, -4.3506e+00, 3.7175e+01, -2.4653e+02, 1.4382e+03, -6.1533e+03, 1.8931e+04, -3.9438e+04, 4.8373e+04, -2.5831e+04),
    6: (-8.2064, -1.3527e+00, 5.2548e+00, -1.5728e+01, 3.4951e+01, -5.4439e+01, 5.6748e+01, -3.7431e+01, 1.4064e+01, -2.2861e+00),
    7: (-0.58478, -6.6133e-01, 7.2546e-01, -6.0733e-01, 2.0276e-01, 1.6103e-01, -2.3901e-01, 1.305e-01, -3.5193e-02, 3.8776e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11366291B2/embodiment-1")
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
