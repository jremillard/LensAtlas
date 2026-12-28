"""US11487090B2/embodiment-1: miniature camera lens, 5 elements, 3.448 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.448 / 2.01
HALF_FIELD = 39.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (1.353, 0.551, (1.5444, 55.82)),
    (5.293, 0.055, None),
    (5.602, 0.225, (1.67, 19.39)),
    (2.817, 0.314, None),  # 5
    (-26.701, 0.415, (1.5444, 55.82)),
    (-7.842, 0.439, None),
    (-11.57, 0.493, (1.5444, 55.82)),
    (-1.194, 0.311, None),
    (-2.768, 0.305, (1.5438, 56.03)),  # 10
    (1.475, 0.41, None),
    (INF, 0.21, (1.5168, 64.21)),
    (INF, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.30314, 3.06e-02, -2.3962e-01, 1.6485e+00, -5.5512e+00, 1.0126e+01, -9.7493e+00, 4.0226e+00, 4.0277e-02, -3.2992e-01),
    3: (-4.7657, -3.4804e-01, 1.0174e+00, -4.116e+00, 1.9958e+01, -6.5891e+01, 1.3062e+02, -1.5094e+02, 9.3518e+01, -2.3946e+01),
    4: (-12.89, -4.1584e-01, 1.0066e+00, -1.2386e+00, 4.2274e+00, -1.8616e+01, 4.2403e+01, -4.9054e+01, 2.7158e+01, -5.4627e+00),
    5: (-3.793, -7.1795e-02, -1.196e+00, 1.7681e+01, -1.056e+02, 3.7426e+02, -8.2081e+02, 1.0887e+03, -7.9764e+02, 2.4788e+02),
    6: (37.357, -2.909e-01, 1.2453e+00, -1.4257e+01, 8.8705e+01, -3.3475e+02, 7.7615e+02, -1.0806e+03, 8.2515e+02, -2.6285e+02),
    7: (58.05, -2.1141e-01, 5.7339e-01, -5.0037e+00, 2.1613e+01, -5.5912e+01, 8.8578e+01, -8.3849e+01, 4.3222e+01, -9.1615e+00),
    8: (-53.322, 1.1562e-02, -1.8591e-01, 2.4349e-01, -6.5914e-01, 1.1494e+00, -1.1895e+00, 6.9097e-01, -2.0218e-01, 2.2889e-02),
    9: (-7.0709, -1.3718e-01, 2.6689e-01, -4.9286e-01, 5.3386e-01, -3.1715e-01, 1.0768e-01, -2.1212e-02, 2.3834e-03, -1.357e-04),
    10: (-3.4691, -1.6994e-01, -8.042e-02, 2.6877e-01, -1.9687e-01, 7.6114e-02, -1.7655e-02, 2.4716e-03, -1.9269e-04, 6.4107e-06),
    11: (-9.9725, -1.9283e-01, 1.3353e-01, -6.6048e-02, 2.2867e-02, -5.7598e-03, 1.0183e-03, -1.1491e-04, 7.2079e-06, -1.8668e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11487090B2/embodiment-1")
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
