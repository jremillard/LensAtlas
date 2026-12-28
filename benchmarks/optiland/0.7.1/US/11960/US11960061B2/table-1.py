"""US11960061B2/table-1: camera lens, 6 elements, 10.274 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.274 / 2.41
HALF_FIELD = 18.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.676, None),  # 1: stop
    (2.906, 1.308, (1.5444, 55.82)),
    (-18.31, 0.763, None),
    (-5.433, 0.288, (1.661, 20.53)),
    (21.515, 1.05, None),  # 5
    (6.151, 0.25, (1.5444, 55.82)),
    (4.492, 1.995, None),
    (-7.551, 0.275, (1.67, 19.39)),
    (-4.431, 0.137, None),
    (-8.447, 0.741, (1.67, 19.39)),  # 10
    (-6.29, 0.753, None),
    (-5.708, 0.322, (1.5346, 55.69)),
    (19.002, 0.791, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.616, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.2007, 3.6452e-04, 4.6727e-06, -3.5158e-05, 4.0603e-05, -3.108e-05, 1.2527e-05, -2.9275e-06, 3.6729e-07, -1.9327e-08),
    3: (-67.037, -1.147e-03, 1.0613e-03, -2.4521e-04, -2.9772e-05, 4.9365e-05, -2.0098e-05, 4.3e-06, -4.8184e-07, 2.2012e-08),
    4: (-61.659, -4.1711e-02, 6.5523e-02, -5.2302e-02, 3.1195e-02, -1.355e-02, 4.081e-03, -7.9699e-04, 9.0027e-05, -4.4419e-06),
    5: (66.314, -1.9078e-04, 2.5165e-02, -7.1973e-03, -6.621e-03, 1.0144e-02, -6.222e-03, 2.1138e-03, -3.8528e-04, 2.9444e-05),
    6: (4.8161, -5.0071e-02, 2.8255e-02, -8.6779e-03, 4.1068e-03, -2.921e-03, 1.5086e-03, -4.4799e-04, 7.0563e-05, -4.6187e-06),
    7: (3.3871, -4.0423e-02, 2.582e-02, -1.1249e-02, 7.3533e-03, -5.2567e-03, 2.572e-03, -7.5195e-04, 1.205e-04, -8.1753e-06),
    8: (9.8712, -1.4726e-02, 1.4871e-02, -9.5031e-03, -3.0599e-03, 4.9474e-03, -2.3086e-03, 5.2615e-04, -5.894e-05, 2.7206e-06),
    9: (1.4554, 8.9291e-03, 1.3958e-02, -2.5669e-02, 1.1979e-02, -1.8706e-03, -4.1184e-04, 2.0961e-04, -3.045e-05, 1.57e-06),
    10: (-0.52428, 2.7703e-02, -9.6647e-03, -1.4328e-02, 1.2622e-02, -4.6286e-03, 9.6001e-04, -1.1812e-04, 8.0703e-06, -2.3571e-07),
    11: (0.30619, 1.3895e-02, -1.2248e-02, 1.9885e-03, 5.5031e-04, -2.9987e-04, 5.9297e-05, -6.1151e-06, 3.0344e-07, -4.5989e-09),
    12: (-1.1095, -1.7244e-02, -2.7075e-03, 5.0039e-03, -1.9096e-03, 3.9946e-04, -5.1943e-05, 4.2203e-06, -1.9782e-07, 4.1054e-09),
    13: (-84.732, -3.4388e-02, 6.3713e-03, 8.3623e-04, -7.4837e-04, 1.8954e-04, -2.6784e-05, 2.2596e-06, -1.0659e-07, 2.164e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11960061B2/table-1")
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
