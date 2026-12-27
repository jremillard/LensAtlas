"""US11644645B2/embodiment-2: wide-angle lens, 4 elements, 1.422 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.422 / 2.2
HALF_FIELD = 57.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.668, None),  # 1: stop
    (-4.759, 0.32, (1.5444, 55.82)),
    (2.372, 0.328, None),
    (2.64, 1.028, (1.5444, 55.82)),
    (5.273, 0.069, None),  # 5
    (0.852, 1.049, (1.5444, 55.82)),
    (-1.04, 0.03, None),
    (1.594, 0.325, (1.67, 19.39)),
    (0.591, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-48.119, 1.0711e+00, -2.8963e+00, 9.3786e+00, -2.192e+01, 2.9827e+01, -9.3618e+00, -3.1826e+01, 4.3983e+01, -1.7956e+01),
    3: (9.7071, 1.5499e+00, 1.8548e+01, -6.4143e+02, 1.1215e+04, -1.1535e+05, 7.2565e+05, -2.7304e+06, 5.643e+06, -4.9123e+06),
    4: (28.298, 2.3988e-01, -1.0528e+01, 2.9615e+02, -5.0023e+03, 5.2172e+04, -3.4116e+05, 1.3554e+06, -2.9847e+06, 2.7747e+06),
    5: (27.864, -2.0034e+00, 6.3955e+00, -1.5411e+01, 3.0312e+00, 1.3251e+02, -4.8203e+02, 8.3527e+02, -7.4876e+02, 2.8217e+02),
    6: (-7.2519, -3.5664e-01, 1.4907e+00, -4.972e+00, 1.1006e+01, -1.694e+01, 1.8976e+01, -1.5167e+01, 7.5404e+00, -1.6703e+00),
    7: (-1.243, 9.8594e-01, -4.4503e+00, 1.1621e+01, -1.9838e+01, 2.0879e+01, -1.1394e+01, 1.3257e+00, 1.3804e+00, -4.3724e-01),
    8: (-17.001, -1.3612e-01, -4.0459e+00, 1.3375e+01, -2.8815e+01, 4.4466e+01, -4.457e+01, 2.6767e+01, -8.6867e+00, 1.1686e+00),
    9: (-2.9385, -8.7056e-01, 1.2393e+00, -1.3197e+00, 9.6162e-01, -3.7044e-01, 1.8284e-02, 3.888e-02, -1.3016e-02, 1.3142e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11644645B2/embodiment-2")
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
