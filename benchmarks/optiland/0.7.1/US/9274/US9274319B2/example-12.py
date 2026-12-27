"""US9274319B2/example-12: miniature camera lens, 5 elements, 3.81 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.81 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.262, None),  # 1: stop
    (1.36442, 0.639, (1.54488, 54.87)),
    (42.90783, 0.125, None),
    (-2.70075, 0.275, (1.6335, 23.62)),
    (81.85147, 0.249, None),  # 5
    (4.30365, 0.28, (1.6335, 23.62)),
    (7.53886, 0.369, None),
    (-1.96839, 0.525, (1.54488, 54.87)),
    (-1.07644, 0.485, None),
    (-11.93508, 0.354, (1.54488, 54.87)),  # 10
    (1.84816, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-1.23069285, -2.380604e-01, 1.2419921e+00, -3.3688527e+00, 2.0298762e+01, -9.469238e+01, 2.3426779e+02, -3.02896e+02, 1.4692552e+02, 1.2740212e+02, -2.601623e+02, 1.9479308e+02, -7.7310333e+01, 1.3786763e+01),
    3: (-11.000008, -7.9573008e-01, 1.3885198e+01, -1.2702593e+02, 6.9101126e+02, -2.3425331e+03, 5.0709516e+03, -6.9556827e+03, 5.638904e+03, -1.9802876e+03, -5.6339009e+02, 7.4558845e+02, -1.8912672e+02, -1.5421209e+00),
    4: (-1.057861729, 3.4641512e-01, 3.3192039e-01, -4.5781706e+00, 8.3851163e+00, 1.59176e+00, 2.8146048e+00, -7.8284118e+01, 1.4232581e+02, -6.8779874e+01, -7.6362937e+00, -4.7643561e+01, 8.3010445e+01, -3.1743271e+01),
    5: (9.000009, -9.2477651e-02, 8.9189913e-01, -2.1744271e-01, -9.2660514e-01, -2.3303626e+00, -1.0367032e+01, 5.1780994e+01, -3.2140369e+01, -7.6691349e+01, 9.0154866e+01, 2.6482694e+01, -7.094633e+01, 2.4582863e+01),
    6: (2.2671936, -7.6199665e-02, -3.9244545e-01, -1.331137e+00, 9.0097115e+00, -1.7030212e+01, 1.5795429e+01, -2.8702286e+01, 6.0637353e+01, -6.0335334e+01, 7.7436809e+01, -1.7083244e+02, 1.8258159e+02, -6.7209507e+01),
    7: (8.2122756, 3.734924e-02, -3.3368966e-01, -7.2065218e-01, 2.6548511e+00, -1.7779146e+00, 4.6976965e+00, -2.8090336e+01, 5.4714461e+01, -5.5326973e+01, 5.441942e+01, -6.4136411e+01, 4.7249923e+01, -1.3530469e+01),
    8: (0.754534, 2.4935506e-01, -8.348407e+00, 7.1388222e+01, -3.0968218e+02, 7.9993295e+02, -1.2692832e+03, 1.1501132e+03, -3.5967408e+02, -3.5438251e+02, 4.1475469e+02, -1.3609676e+02, -9.0025917e+00, 1.0055197e+01),
    9: (-1.98034463, 2.3614818e-01, -2.667402e+00, 1.1691275e+01, -2.921274e+01, 4.222135e+01, -2.9657864e+01, -2.9055932e+00, 2.2496993e+01, -1.6229965e+01, 3.3501082e+00, 1.360784e+00, -8.1711446e-01, 1.2022703e-01),
    10: (-11.000032, -3.6491284e-01, 1.9441855e-01, 1.8692083e-01, -6.1775797e-02, -1.2692401e-01, -2.0209953e-01, 5.1207881e-01, -3.6786237e-01, 9.9417768e-02, 1.3382468e-02, -1.7581966e-02, 5.1468751e-03, -5.7080172e-04),
    11: (-0.87455124, -5.8379722e-01, 4.8697271e-01, 2.1799281e-02, -1.3459927e-01, -1.4897639e-01, 2.7472673e-01, -1.9214064e-01, 1.2998945e-01, -1.0815188e-01, 6.8453592e-02, -2.6152539e-02, 5.4265135e-03, -4.7393917e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9274319B2/example-12")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
