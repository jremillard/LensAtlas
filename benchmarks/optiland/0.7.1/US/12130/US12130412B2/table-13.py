"""US12130412B2/table-13: miniature camera lens, 5 elements, 3.342 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.342 / 2.06
HALF_FIELD = 41.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.215, None),  # 1: stop
    (1.503, 0.463, (1.5444, 55.82)),
    (3.756, 0.071, None),
    (2.072, 0.223, (1.67, 19.39)),
    (1.613, 0.384, None),  # 5
    (6.606, 0.307, (1.5444, 55.82)),
    (13.211, 0.484, None),
    (4.972, 0.472, (1.5444, 55.82)),
    (-3.461, 0.488, None),
    (4.225, 0.375, (1.5346, 55.69)),  # 10
    (1.237, 0.3, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.423, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.2312, 3.7534e-02, 1.215e-01, -5.2673e-01, 1.579e+00, -4.9315e+00, 9.9182e+00, -1.1643e+01, 7.3449e+00, -1.9491e+00),
    3: (-70.22, -4.4216e-01, 1.0962e+00, -1.0154e+00, -3.2181e+00, 1.1902e+01, -1.636e+01, 1.0974e+01, -4.5265e+00, 1.7496e+00),
    4: (-7.3021, -4.4442e-01, 5.337e-01, 3.8944e+00, -2.0598e+01, 5.5399e+01, -9.4003e+01, 9.8794e+01, -5.6362e+01, 1.2189e+01),
    5: (-19.155, 1.6727e-01, 2.0272e-02, 1.293e+00, -9.0362e+00, 3.0447e+01, -5.1761e+01, 4.7746e+01, -3.4855e+01, 2.281e+01),
    6: (48.484, -3.004e-01, 1.3697e-01, 3.7234e-01, -3.1905e+00, 1.3276e+01, -3.5016e+01, 5.3609e+01, -4.3096e+01, 1.4225e+01),
    7: (74.396, -2.3052e-01, 7.6527e-02, -3.4723e-01, 1.4774e+00, -4.0384e+00, 6.4375e+00, -5.825e+00, 2.7029e+00, -4.6103e-01),
    8: (-38.044, -2.143e-02, -3.5476e-02, -3.9588e-04, 5.0769e-02, -6.4517e-02, 3.6789e-02, -1.0721e-02, 1.571e-03, -9.1914e-05),
    9: (-2.4752, -5.5893e-02, 6.9415e-02, -9.9171e-02, 1.3294e-01, -9.5069e-02, 3.7666e-02, -8.5047e-03, 1.0333e-03, -5.2617e-05),
    10: (-11.177, -6.4799e-01, 5.7249e-01, -2.954e-01, 1.0582e-01, -2.683e-02, 4.669e-03, -5.2502e-04, 3.4137e-05, -9.7109e-07),
    11: (-7.1147, -2.4139e-01, 1.9805e-01, -1.0005e-01, 3.3769e-02, -7.687e-03, 1.1491e-03, -1.0735e-04, 5.6681e-06, -1.2895e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12130412B2/table-13")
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
