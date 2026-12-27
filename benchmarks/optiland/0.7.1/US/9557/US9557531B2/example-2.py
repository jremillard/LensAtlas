"""US9557531B2/example-2: miniature camera lens, 6 elements, 4.022 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.022 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.68417, 0.899, (1.544, 55.9)),  # 1
    (5.18071, 0.05, None),
    (INF, 0.223, None),  # 3: stop
    (-3.67989, 0.164, (1.65, 21.4)),
    (40.61889, 0.195, None),  # 5
    (2.3051, 0.594, (1.54126, 51.66)),
    (45.5673, 0.482, None),
    (-1.70609, 0.411, (1.544, 55.9)),
    (-1.03708, 0.186, None),
    (-8.47024, 0.299, (1.583, 30.2)),  # 10
    (6.51788, 0.208, None),
    (7.51066, 0.386, (1.53, 55.8)),
    (1.96702, 0.416, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.284, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    1: (1.1662748, -8.541143e-03, 0.0, -1.7189834e-01, 0.0, 4.6422647e-01, 0.0, -7.5892782e-01, 0.0, 5.9658338e-01, 0.0, -1.9558192e-01),
    2: (15.7572, -4.2596419e-02, 0.0, 8.7156265e-03, 0.0, -2.1226758e-01, 0.0, 6.1042416e-01, 0.0, -7.7778307e-01, 0.0, 3.3026735e-01),
    4: (-20.053554, -8.6108724e-02, 0.0, 5.1243774e-01, 0.0, -1.3298766e+00, 0.0, 2.3006721e+00, 0.0, -2.3754481e+00, 0.0, 9.727339e-01),
    5: (354.78, -9.2653395e-02, 0.0, 6.3637722e-01, 0.0, -1.2211988e+00, 0.0, 1.7463512e+00, 0.0, -1.6080309e+00, 0.0, 6.1629275e-01),
    6: (3.5890193, -1.8801415e+00, 1.8712615e+01, -1.016824e+02, 3.2899732e+02, -6.7064614e+02, 8.7150986e+02, -7.0175701e+02, 3.195669e+02, -6.3025651e+01, 0.0, 0.0),
    7: (1420.9279, -1.2593846e+00, 1.0316291e+01, -4.2633456e+01, 1.0358013e+02, -1.5914036e+02, 1.5693989e+02, -9.6832808e+01, 3.4329265e+01, -5.4059723e+00, 0.0, 0.0),
    8: (-7.5267559, 6.7413815e-01, -3.2030214e+00, -5.1188e+00, 5.7866339e+01, -1.5462403e+02, 2.0960033e+02, -1.5780203e+02, 6.2985543e+01, -1.0446186e+01, 0.0, 0.0),
    9: (-1.14851723, -1.1953194e+00, 1.2153457e+01, -5.5136172e+01, 1.5069607e+02, -2.562446e+02, 2.6936969e+02, -1.6939258e+02, 5.8314086e+01, -8.4546889e+00, 0.0, 0.0),
    10: (9.824805, -6.1379076e+00, 3.6548801e+01, -1.125753e+02, 2.2380769e+02, -2.9888497e+02, 2.6253789e+02, -1.44168e+02, 4.4681548e+01, -5.9550003e+00, 0.0, 0.0),
    11: (11.990743, -6.8227707e+00, 3.3792454e+01, -9.438969e+01, 1.7692871e+02, -2.2490948e+02, 1.8782183e+02, -9.7784954e+01, 2.8671804e+01, -3.6093069e+00, 0.0, 0.0),
    12: (17.267238, -4.7196714e+00, 1.9765792e+01, -4.7151741e+01, 7.6268701e+01, -8.4580556e+01, 6.2386337e+01, -2.9020572e+01, 7.6771172e+00, -8.7933635e-01, 0.0, 0.0),
    13: (-3.1440451, -7.9742665e-01, 2.538386e+00, -5.4069562e+00, 7.9378298e+00, -7.6193351e+00, 4.6373243e+00, -1.7213884e+00, 3.5550283e-01, -3.1323911e-02, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557531B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
