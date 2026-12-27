"""US11366293B2/embodiment-3: wide-angle lens, 4 elements, 1.028 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.028 / 2.2
HALF_FIELD = 51.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.384, None),  # 1: stop
    (1.38, 0.185, (1.6153, 25.94)),
    (0.722, 0.212, None),
    (7.819, 0.891, (1.5444, 55.82)),
    (0.784, 0.055, None),  # 5
    (0.406, 0.898, (1.5444, 55.82)),
    (-0.552, 0.163, None),
    (-0.32, 0.264, (1.67, 19.39)),
    (-0.491, 0.191, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.3632, 2.1631e+00, -5.8074e+00, 4.0311e+01, -1.6475e+02, 6.4018e+02, -1.0059e+03, 5.8045e+02, 2.3409e+03, 6.4641e+03),
    3: (3.5889, 3.8727e+00, -4.2551e+01, 1.2466e+03, -2.4601e+04, 3.055e+05, -2.0938e+06, 6.6523e+06, 4.3762e+06, -6.9402e+07),
    4: (200.0, -2.0944e-01, 2.4306e+01, -2.3808e+02, -6.3885e+02, -6.9991e+03, 3.4394e+05, 4.5423e+06, 1.2099e+07, -1.1056e+09),
    5: (-45.637, -3.3813e+00, 1.22e+01, -4.218e+01, 9.8839e+01, -1.3125e+02, 7.1796e+01, 7.2419e+00, 5.5914e+00, 1.2036e+01),
    6: (-6.4884, -7.2053e-02, -7.6077e-01, 3.4132e+00, -1.0891e+01, 2.0747e+01, -1.9491e+01, 6.578e+00, 2.0895e-01, -6.0878e-03),
    7: (-1.3311, 1.4559e+00, -4.2723e+00, 1.1058e+01, -2.79e+01, 4.668e+01, -4.0854e+01, 1.4413e+01, -1.1864e-01, -2.0229e-01),
    8: (-2.0544, -1.1405e+00, 1.0351e+01, -3.5011e+01, 6.5333e+01, -7.2233e+01, 4.3952e+01, -1.1202e+01, 1.904e-02, 3.4971e-02),
    9: (-3.2669, -1.2455e+00, 6.8536e+00, -1.2908e+01, 1.2589e+01, -6.8701e+00, 1.9614e+00, -2.087e-01, 2.1115e-03, -5.0077e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11366293B2/embodiment-3")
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
