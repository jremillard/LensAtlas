"""US10871633B2/embodiment-3: miniature camera lens, 6 elements, 3.341 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.341 / 2
HALF_FIELD = 41.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.596, 0.21, (1.661, 20.373)),
    (1.255, 0.101, None),
    (2.157, 0.375, (1.883, 40.765)),
    (4.429, 0.114, None),  # 5
    (2.62, 0.374, (1.564, 60.667)),
    (20.606, 0.323, None),
    (-5.445, 0.462, (1.535, 56.093)),
    (-2.181, 0.249, None),
    (-0.721, 0.358, (1.661, 20.373)),  # 10
    (-1.142, 0.03, None),
    (1.674, 1.019, (1.535, 56.093)),
    (1.717, 0.774, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3087, -1.3001e-01, 1.0568e-01, -2.0905e-01, -1.8617e-02, 1.802e-01, 1.3428e-01, -2.0629e-01),
    3: (-2.2143, -1.2361e-01, 2.395e-01, -1.7427e-01, -3.6789e-01, 1.976e-01, 6.7982e-01, -5.4028e-01),
    4: (2.8874, -1.2495e-01, 2.0366e-01, -1.1059e-01, -9.9395e-02, -3.8792e-03, 1.3577e-02, 4.6276e-02),
    5: (-127.55, 1.4465e-02, -4.0822e-02, 1.3611e-01, 7.3203e-02, -2.619e-01, -2.6287e-01, 3.5966e-01),
    6: (0.13871, -1.4936e-01, 1.9607e-01, -1.4058e-01, -3.9867e-02, 8.0902e-03, 4.2666e-02, -1.9137e-01),
    7: (-27.896, -9.2055e-02, -3.9066e-02, -3.0925e-02, -9.1345e-03, -3.252e-02, -3.1375e-02, -4.8792e-03),
    8: (30.224, -1.7665e-01, -5.4458e-02, -3.2127e-02, -3.5977e-02, 8.1928e-02, 8.4293e-02, -3.001e-02),
    9: (2.71, -7.4383e-02, 3.6894e-03, 8.0285e-03, 7.9346e-03, 3.8698e-02, 2.8743e-02, -3.1584e-02),
    10: (-3.1619, -6.7535e-02, -1.0648e-02, -8.2669e-03, 1.4213e-02, 9.6052e-03, -6.6607e-03, -9.9269e-03),
    11: (-2.9969, -6.1822e-03, -1.052e-02, 6.001e-03, 1.8839e-03, 6.1217e-04, 5.4579e-04, -1.2505e-04),
    12: (-11.142, -1.1543e-01, 1.6859e-02, 1.0682e-03, 6.6869e-05, -2.6672e-05, -1.9321e-05, 3.2327e-06),
    13: (-4.955, -5.6249e-02, 1.3333e-02, -2.2589e-03, 1.512e-04, 2.2782e-06, -6.2316e-07, -2.0678e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10871633B2/embodiment-3")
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
