"""US11644648B2/embodiment-2: wide-angle lens, 6 elements, 3.141 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.141 / 2.4
HALF_FIELD = 45.765

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.018, None),  # 1: stop
    (3.65, 0.363, (1.5445, 55.99)),
    (5.416, 0.072, None),
    (-7.002, 0.294, (1.5445, 55.99)),
    (-2.122, 0.12, None),  # 5
    (2.978, 0.262, (1.6613, 20.37)),
    (2.622, 0.433, None),
    (-3.959, 0.514, (1.5352, 56.09)),
    (-1.879, 0.335, None),
    (-0.703, 0.235, (1.6713, 19.24)),  # 10
    (-0.885, 0.03, None),
    (0.953, 0.574, (1.5352, 56.09)),
    (0.837, 1.153, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (5.3751, -1.2698e-01, 5.3503e-01, -9.2849e+00, 6.1279e+01, -2.0537e+02, 3.4176e+02, -2.2419e+02),
    3: (-9.2303, -1.4641e-01, 7.2541e-01, -5.4579e+00, 1.5801e+01, -1.5046e+01, -6.2339e+00, 8.7725e+00),
    4: (49.159, 4.9407e-02, 2.9214e-01, -2.384e+00, 7.1944e+00, -5.8851e+00, -9.506e-01, -4.0497e+00),
    5: (0.94152, -6.0832e-02, 3.7152e-01, -1.0367e+00, 1.4093e+00, 1.9638e+00, -6.2838e+00, 3.5174e+00),
    6: (-52.538, -1.0334e-01, -1.5387e-01, -5.3835e-02, 3.7034e-01, -3.1348e-01, -3.5765e-01, 5.224e-01),
    7: (-26.076, -1.078e-01, -1.211e-01, 5.3845e-03, 6.0331e-02, -3.9847e-02, -5.7741e-02, 7.9301e-02),
    8: (-11.774, -7.803e-02, 3.6367e-02, -3.5601e-03, -3.1141e-02, 7.4549e-03, 6.6497e-02, -3.9034e-02),
    9: (1.1062, -8.0222e-02, 5.1701e-02, 1.422e-02, 6.0209e-03, 1.0851e-02, 2.6841e-03, -5.528e-03),
    10: (-3.9921, -3.1915e-02, -4.086e-03, 1.318e-02, -2.9833e-03, -5.7343e-03, -1.9303e-03, 9.7896e-04),
    11: (-3.364, 5.5752e-02, -1.3179e-02, -2.2921e-03, -3.2554e-04, -2.3916e-06, 8.7918e-05, 8.4018e-05),
    12: (-4.1124, -5.4108e-02, 3.7044e-03, 2.1833e-04, 3.4868e-05, -1.2578e-06, -1.6673e-06, -2.7547e-07),
    13: (-3.2285, -4.343e-02, 7.3954e-03, -8.666e-04, 3.4152e-05, 1.89e-06, 7.8688e-08, -4.2247e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11644648B2/embodiment-2")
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
