"""US9235200B2/example-4: miniature camera lens, 6 elements, 2.888 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.888 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.78497, 0.275, (1.63351, 23.63)),  # 1
    (2.50107, 0.22, None),
    (INF, -0.02, None),  # 3: stop
    (2.77972, 0.458, (1.54492, 55.89)),
    (-2.62973, 0.466, None),  # 5
    (-1.71139, 0.275, (1.63351, 23.63)),
    (58.41343, 0.079, None),
    (-6.66998, 0.32, (1.54492, 55.89)),
    (100.04106, 0.07, None),
    (4.02789, 0.715, (1.54492, 55.89)),  # 10
    (-0.98834, 0.07, None),
    (1.69746, 0.507, (1.54492, 55.89)),
    (0.66004, 0.6, None),
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 0.415, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-2.0168903, 7.0943423e-04, -4.1362227e-02, 2.2262497e-01, -4.7588984e-01, 1.9507864e-01, 5.9045988e-01, -9.0562026e-01, 3.7700151e-01),
    2: (-7.0562391, 1.3083403e-02, -4.0887366e-02, 7.2266838e-01, -9.6797873e-01, -3.7128847e+00, 1.517286e+01, -2.0393657e+01, 9.9970287e+00),
    4: (-11.476225, -3.9312849e-02, 2.7709486e-01, -6.4918688e-01, 9.8077679e-01, -5.6238018e-01, -1.6567907e+00, 3.6822159e+00, -2.4953782e+00),
    5: (-1.99449394, 6.9908004e-04, -1.8645421e-01, 5.5978947e-04, 9.6963286e-02, -2.2314406e-01, -6.9010726e-01, 1.6565018e+00, -1.117107e+00),
    6: (-6.8323205, -5.087701e-02, -7.2096239e-01, 7.619752e-01, -1.3844374e+00, 5.4045932e-01, 3.8110848e+00, -5.9497554e+00, 2.7189931e+00),
    7: (48.33484, -1.0095959e-02, -1.0444481e+00, 1.8219311e+00, -1.3816693e+00, 5.5517088e-01, -1.8059901e-01, 2.1874382e-01, -1.691527e-01),
    8: (18.511756, -1.0863742e-01, -2.2058305e-01, -3.5468442e-01, 3.1371862e+00, -3.9829934e+00, 9.4351492e-01, 1.1273319e+00, -5.6593853e-01),
    9: (49.000024, -2.375847e-01, 1.1089749e-01, -9.321686e-01, 1.8604655e+00, -8.4197002e-01, -3.2136838e-01, -3.4359909e-02, 2.0018952e-01),
    10: (-26.862713, -1.0217054e-01, -1.3596677e-01, -5.1997229e-02, 2.8123902e-01, -8.9224255e-03, -1.3843268e-01, -5.4654004e-02, 5.8617666e-02),
    11: (-2.2608919, -3.0055803e-01, 7.7660357e-01, -7.9012195e-01, 1.6455294e-01, 1.5891352e-01, -8.3114808e-03, -4.3187161e-02, 7.3241576e-03),
    12: (-3.9617889, -2.6119534e-01, 2.2377837e-02, -7.0271033e-02, 2.3020893e-01, -1.7711406e-01, 6.118583e-02, -1.0051485e-02, 6.2475922e-04),
    13: (-3.6887776, 2.798795e-02, -3.5401624e-01, 3.6596321e-01, -1.3444145e-01, -1.5560453e-02, 2.7548718e-02, -8.0011039e-03, 7.7793132e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9235200B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
