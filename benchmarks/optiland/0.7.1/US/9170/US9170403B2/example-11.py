"""US9170403B2/example-11: five-element miniature lens with odd aspheres. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
FOCAL = 3.37

L1 = L4 = (1.54488, 54.87)
L2 = (1.63351, 23.63)
L3 = L5 = (1.53391, 55.89)
FILTER = (1.51633, 64.14)

ROWS = [  # radius, thickness, glass, k, A3 to A10
    (INF, -0.099, None),
    (1.47495, 0.304, L1, -0.103465, -9.88641e-03, 1.11609e-01, -7.50053e-01, 2.50501e+00, -4.49147e+00, 3.56952e+00, -1.68512e-01, -1.08434e+00),
    (4.67568, 0.281, None, 20.1757, 9.52956e-03, -1.54771e-01, 1.27964e-01, -3.57145e-01, 7.43929e-01, -1.3874e+00, 1.35012e+00, -6.85576e-01),
    (50.64056, 0.251, L2, -119.248, 6.80263e-02, -1.19389e+00, 4.7913e+00, -1.36167e+01, 2.30965e+01, -2.23672e+01, 1.14086e+01, -2.18276e+00),
    (4.15412, 0.221, None, -24.3915, 1.44684e-01, -1.42633e+00, 4.09397e+00, -7.78151e+00, 9.48406e+00, -7.19698e+00, 3.71669e+00, -1.02447e+00),
    (2.72195, 0.425, L3, -16.5828, 4.69063e-02, -3.89385e-01, -7.78566e-02, 2.57858e+00, -5.68732e+00, 4.97355e+00, -1.45745e+00, -7.70742e-02),
    (2.64394, 0.228, None, 0.10695, -2.30069e-01, 7.27444e-01, -3.42312e+00, 7.94825e+00, -1.0382e+01, 7.80246e+00, -3.42859e+00, 7.32922e-01),
    (1.88715, 0.232, L4, 1.30082, -3.39687e-01, -3.0593e-01, 7.97371e-01, -1.67446e+00, 2.55087e+00, -1.77538e+00, 1.8845e-01, 1.37227e-01),
    (3.41556, 0.453, None, -6.29345, -3.76088e-01, -2.68967e-01, 2.65203e-02, 1.22084e+00, -1.88887e+00, 1.54781e+00, -6.95259e-01, 1.28082e-01),
    (1.32287, 0.715, L5, -3.30396, 4.35783e-04, -8.39171e-01, 6.63581e-01, -5.24603e-02, -1.50354e-01, 1.01801e-01, -3.38581e-02, 4.74833e-03),
    (0.96345, 0.686, None, -3.16101, 1.20334e-03, -4.44489e-01, 4.91711e-01, -1.99449e-01, -5.15052e-03, 3.15914e-02, -1.02985e-02, 1.10339e-03),
    (INF, 0.11, FILTER),
    (INF, 0.186, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, epd):
    lens = Optic("US9170403B2/example-11")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 1,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, FOCAL / 4).paraxial.f2())}  # F/4: no F-number given
# Back focus in air: the lens cut after surface 11, the last one with power.
y, u = build(ROWS[:11], FOCAL / 4).paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
print(json.dumps(out))
