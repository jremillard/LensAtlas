"""US9279958B2/example-3: miniature camera lens, 6 elements, 2.877 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.877 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-13.30588, 1.0375, (1.54488, 54.87)),  # 1
    (5.49735, 1.04346, None),
    (5.11011, 0.45002, (1.63361, 23.62)),
    (11.38629, 1.19325, None),
    (INF, 0.09999, None),  # 5: stop
    (2.43155, 0.7603, (1.54488, 54.87)),
    (-2.81509, 0.27471, None),
    (-3.40779, 0.48301, (1.63361, 23.62)),
    (4.58893, 0.51766, None),
    (-14.14949, 1.4047, (1.54488, 54.87)),  # 10
    (-0.86268, 0.0888, None),
    (-65.63665, 0.5969, (1.54488, 54.87)),
    (1.18343, 0.63328, None),
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 0.56842, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    1: (-1.1651596, 8.1869015e-02, -1.4194832e-01, 2.2795539e-01, -2.4608709e-01, 1.6374131e-01, -6.7292794e-02, 1.6732248e-02, -2.3093768e-03, 1.3568121e-04),
    2: (-0.22600841, 4.2284207e-01, -1.8636833e+00, 4.7267987e+00, -7.005433e+00, 6.4074861e+00, -3.6754795e+00, 1.2842501e+00, -2.4861025e-01, 2.0338247e-02),
    3: (-1.97722268, 9.2563714e-02, -1.3408373e-02, 1.818214e-01, -8.834792e-01, 1.6049699e+00, -1.521287e+00, 7.7889875e-01, -2.0596374e-01, 2.2941069e-02),
    4: (-1.50357459, 5.4852516e-03, 6.8174788e-01, -2.3438815e+00, 4.1757617e+00, -4.3141847e+00, 2.5085783e+00, -7.2552914e-01, 4.9803772e-02, 1.468177e-02),
    6: (1.8139498, 5.3266064e-02, -5.473442e-01, 4.0169225e+00, -1.6902204e+01, 4.3236231e+01, -6.8951433e+01, 6.664732e+01, -3.5586778e+01, 7.9720118e+00),
    7: (-6.9806389, 2.945876e-01, -4.4618258e+00, 2.6539962e+01, -9.0323065e+01, 1.8887923e+02, -2.4776719e+02, 1.988193e+02, -8.9265223e+01, 1.7166674e+01),
    8: (4.9382314, 1.8976407e-01, -3.5684033e+00, 1.7736198e+01, -5.1746828e+01, 9.4080055e+01, -1.0797748e+02, 7.5799107e+01, -2.9568479e+01, 4.9288468e+00),
    9: (-2.0955538, -1.9053123e-01, 7.4769912e-01, -2.5524348e+00, 5.0190323e+00, -5.8972497e+00, 4.0108561e+00, -1.2492521e+00, -6.7123134e-02, 1.1082911e-01),
    10: (-2.1571197, 1.503957e-01, -1.0685346e+00, 3.5650966e+00, -7.0946948e+00, 9.0450186e+00, -7.6606438e+00, 4.2108612e+00, -1.3701852e+00, 1.9890102e-01),
    11: (-3.4304474, 8.7864029e-01, -5.5562991e+00, 1.6263366e+01, -2.9258887e+01, 3.4166043e+01, -2.5948413e+01, 1.2375761e+01, -3.3703299e+00, 3.9998737e-01),
    12: (-8.0726114, 1.0507833e+00, -3.8021179e+00, 6.9037833e+00, -7.9702054e+00, 6.0090808e+00, -2.9278505e+00, 8.9104876e-01, -1.547378e-01, 1.1749302e-02),
    13: (-6.5805058, 5.5650876e-01, -2.1385682e+00, 3.6908592e+00, -3.8765732e+00, 2.6172151e+00, -1.1374227e+00, 3.0774049e-01, -4.7182338e-02, 3.1269237e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9279958B2/example-3")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
