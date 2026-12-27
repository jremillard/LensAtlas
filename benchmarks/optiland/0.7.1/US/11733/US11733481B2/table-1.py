"""US11733481B2/table-1: camera lens, 5 elements, 11.813 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.813 / 2.4
HALF_FIELD = 16.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.076, None),  # 1: stop
    (3.191, 1.436, (1.5444, 55.82)),
    (-16.602, 0.654, None),
    (40.364, 0.296, (1.67, 19.39)),
    (4.544, 1.199, None),  # 5
    (-48.863, 0.469, (1.5444, 55.82)),
    (17.641, 2.652, None),
    (-15.957, 0.748, (1.67, 19.39)),
    (-4.976, 0.03, None),
    (35.848, 0.28, (1.5444, 55.82)),  # 10
    (4.136, 0.459, None),
    (INF, 0.229, (1.5168, 64.17)),
    (INF, 1.949, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.36658, 1.0246e-03, 5.1392e-05, -1.9011e-05, 9.7435e-06, -4.3875e-06, 1.1787e-06, -1.9246e-07, 1.7307e-08, -6.6568e-10),
    3: (-34.043, 6.1467e-03, -1.7865e-03, 4.7513e-04, -1.1166e-04, 2.2124e-05, -3.4018e-06, 3.6273e-07, -2.3122e-08, 6.4851e-10),
    4: (-99.0, 2.2719e-02, -1.3523e-02, 8.7513e-03, -4.4252e-03, 1.747e-03, -4.9995e-04, 9.4291e-05, -1.0323e-05, 4.9425e-07),
    5: (4.4867, 1.7096e-02, -1.2646e-02, 1.0359e-02, -5.9757e-03, 2.6639e-03, -8.0059e-04, 1.3516e-04, -8.7728e-06, -3.0949e-07),
    6: (99.0, 2.8557e-02, 4.8354e-04, 1.5832e-03, -1.2911e-03, 8.3228e-04, -3.7273e-04, 1.0424e-04, -1.6243e-05, 1.0578e-06),
    7: (61.666, 3.0107e-02, 1.6701e-03, -1.3362e-04, 8.0165e-04, -6.7404e-04, 3.4516e-04, -1.0683e-04, 1.9288e-05, -1.6557e-06),
    8: (17.601, 1.0216e-03, -2.9187e-03, 5.5489e-05, 4.5791e-04, -3.0579e-04, 1.0015e-04, -1.8469e-05, 1.8333e-06, -7.537e-08),
    9: (-0.41369, -5.9988e-03, 1.4022e-03, -4.2147e-05, -2.1457e-04, -1.437e-06, 3.0789e-05, -8.8061e-06, 1.0066e-06, -4.1983e-08),
    10: (-99.0, -1.0752e-01, 5.1569e-02, -1.5674e-02, 2.5999e-03, -9.1737e-05, -4.8457e-05, 9.4575e-06, -7.2421e-07, 2.1071e-08),
    11: (-20.4, -7.2651e-02, 3.8297e-02, -1.4555e-02, 3.8734e-03, -7.1718e-04, 8.9701e-05, -7.2057e-06, 3.3453e-07, -6.7959e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11733481B2/table-1")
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
