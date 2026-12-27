"""US9823439B2/example-5: miniature camera lens, 5 elements, 4.043 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.043 / 2.08
HALF_FIELD = 38.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.295, None),  # 1: stop
    (1.486, 0.6, (1.5438, 55.57)),
    (6.059, 0.056, None),
    (18.484, 0.218, (1.6499, 21.53)),
    (4.892, 0.452, None),  # 5
    (-14.483, 0.314, (1.5348, 55.66)),
    (-11.043, 0.596, None),
    (12.799, 0.664, (1.5438, 55.57)),
    (-2.044, 0.148, None),
    (8.352, 0.442, (1.5348, 55.66)),  # 10
    (1.084, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.657, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.344, 4.03e-02, 4.273e-02, -8.874e-02, 7.367e-02, -3.36e-02, -2.225e-02, 0.0),
    3: (0.0, -2.313e-01, 5.078e-02, 6.704e-01, -1.422e+00, 1.213e+00, -4.396e-01, 2.752e-02),
    4: (0.0, -2.629e-01, 3.76e-01, 3.821e-01, -1.31e+00, 1.168e+00, -2.053e-01, -1.317e-01),
    5: (-26.7, -4.55e-02, 4.477e-01, -9.168e-01, 2.842e+00, -5.924e+00, 6.42e+00, -2.649e+00),
    6: (0.0, -2.439e-01, 1.796e-01, -1.084e+00, 3.617e+00, -6.383e+00, 5.705e+00, -1.914e+00),
    7: (0.0, -2.094e-01, 9.685e-02, -5.197e-01, 1.362e+00, -1.793e+00, 1.193e+00, -2.956e-01),
    8: (30.37, 1.193e-01, -1.733e-01, 6.656e-02, 7.41e-03, -2.235e-02, 8.81e-03, -1.073e-03),
    9: (-10.77, 3.171e-01, -3.293e-01, 1.824e-01, -6.522e-02, 1.436e-02, -1.724e-03, 8.529e-05),
    10: (0.0, -7.693e-02, -4.885e-02, 4.331e-02, -1.259e-02, 1.804e-03, -1.275e-04, 3.463e-06),
    11: (-6.378, -9.603e-02, 3.27e-02, -9.903e-03, 2.045e-03, -2.34e-04, 1.155e-05, -7.844e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9823439B2/example-5")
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
