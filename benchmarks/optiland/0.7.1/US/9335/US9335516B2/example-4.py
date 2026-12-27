"""US9335516B2/example-4: miniature camera lens, 5 elements, 3.982 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.982 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.18819, 0.523, (1.544, 55.9)),  # 1
    (13.89063, 0.031, None),
    (INF, 0.059, None),  # 3: stop
    (-12.50141, 0.25, (1.632, 23.4)),
    (4.00394, 0.325, None),  # 5
    (-2.93085, 0.3, (1.632, 23.4)),
    (-2.76041, 0.58, None),
    (-1.91282, 0.34, (1.544, 55.9)),
    (-1.30162, 0.25, None),
    (13.89063, 0.597, (1.544, 55.9)),  # 10
    (1.54878, 0.3, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.502, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.8016071, 2.8123464e-01, -1.3583831e-01, 3.6639433e-01, -7.6705331e-01, 1.0000079e+00, -4.948632e-01),
    2: (-21.0, 3.0173843e-02, -7.4814153e-02, 2.5316096e-01, -4.2885223e-01, 2.3677245e-01, 1.4791254e-02),
    4: (9.000009, 8.8527938e-02, -1.2755177e-01, 5.6293159e-01, -1.6544743e+00, 2.4393387e+00, -1.2995851e+00),
    5: (8.99999, 3.9010611e-02, 5.2313102e-01, -2.2333088e+00, 6.0912109e+00, -9.2550734e+00, 6.8523991e+00),
    6: (8.7403068, -1.087011e-01, -1.6513291e-01, 2.3221987e-01, -6.9392395e-02, -7.0517155e-01, 9.306479e-01),
    7: (6.6758054, -3.0962616e-02, -9.9395291e-02, 3.1291427e-01, -4.2118865e-01, 3.9668167e-01, 1.6035839e-03),
    8: (0.8303428, 3.9554427e-02, 3.605407e-01, -7.7818446e-01, 6.1259072e-01, -2.1651654e-01, 3.179926e-02),
    9: (-7.8475285, -2.0224009e-01, 5.5277708e-01, -7.145742e-01, 4.4019942e-01, -1.292025e-01, 1.4585562e-02),
    10: (-21.0, -1.004043e-01, 3.5891893e-03, 1.8320707e-02, -6.6792074e-03, 9.6517485e-04, -5.1929589e-05),
    11: (-8.7343857, -7.4387761e-02, 1.7812663e-02, -4.9262258e-03, 9.9352118e-04, -1.2447077e-04, 7.2836769e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9335516B2/example-4")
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
