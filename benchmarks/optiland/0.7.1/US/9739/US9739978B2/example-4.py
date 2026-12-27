"""US9739978B2/example-4: miniature camera lens, 6 elements, 4.91 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.91 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14946, None),  # 1: stop
    (1.8408, 0.7489, (1.54488, 54.867)),
    (-54.54953, 0.10129, None),
    (5.30867, 0.22184, (1.6335, 23.618)),
    (2.07211, 0.59445, None),  # 5
    (6.9405, 0.45247, (1.54488, 54.867)),
    (62.66474, 0.50919, None),
    (-2.92722, 0.28406, (1.54488, 54.867)),
    (-3.35058, 0.07695, None),
    (-165.67545, 0.40506, (1.6335, 23.618)),  # 10
    (-3.23498, 0.31236, None),
    (-118.64521, 0.56796, (1.54488, 54.867)),
    (1.65616, 0.47831, None),
    (INF, 0.25111, (1.51633, 64.141)),
    (INF, 0.44713, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    2: (0.0706328, -9.9477431e-02, 6.1876552e-01, -1.6992018e+00, 1.7225353e+00, 1.5376895e+00, -5.9965506e+00, 6.1601205e+00, -2.0275173e+00, -9.5273122e-01, 9.1872164e-01, -2.0220737e-01),
    3: (-3095.8321, -1.1429814e-01, 5.1408333e-01, -4.8444377e+00, 2.2965448e+01, -5.8328695e+01, 8.7592769e+01, -7.8887784e+01, 3.9309282e+01, -7.2647659e+00, -1.6919192e+00, 7.1138245e-01),
    4: (-47.59441, -1.9797265e-01, 3.2236729e-01, -3.2925955e+00, 1.7150529e+01, -4.0476016e+01, 4.9038421e+01, -2.3655125e+01, -1.2404877e+01, 2.3261148e+01, -1.1994606e+01, 2.2245623e+00),
    5: (-8.3261664, -4.3375934e-02, -1.6506388e-01, 6.8287537e-01, -5.2396005e-01, 1.3512965e+00, -4.7029179e+00, 5.0420182e+00, 1.9793539e+00, -8.1051572e+00, 6.0802884e+00, -1.5392376e+00),
    6: (17.706947, -1.1365904e-01, 4.5090544e-02, 8.6031257e-01, -5.0135708e+00, 1.2287961e+01, -1.5183273e+01, 6.772498e+00, 5.8423985e+00, -9.7298772e+00, 5.1591549e+00, -1.0040108e+00),
    7: (8.9678104, -7.6123773e-02, 8.4131971e-02, -3.4172274e-01, 3.0100695e-01, 3.5830958e-01, -7.1541325e-01, -1.1390427e-01, 8.7213604e-01, -4.7823457e-01, -4.6858103e-02, 6.660248e-02),
    8: (-167.45889, -9.5455106e-01, 1.2485834e+00, 3.9243408e+00, -1.6066542e+01, 2.1426461e+01, -5.176808e+00, -1.9765639e+01, 2.7193337e+01, -1.6144137e+01, 4.6877375e+00, -5.3304615e-01),
    9: (-0.49844571, -5.3368638e-01, 6.0761272e-01, -5.2888342e-01, 1.4271801e+00, -1.9560945e+00, 5.7243605e-01, 1.4539025e+00, -1.9610001e+00, 1.0962766e+00, -2.9816315e-01, 3.2185241e-02),
    10: (-3.8138469, -4.391287e-01, 6.7258941e-01, -1.3117908e+00, 2.9940539e+00, -3.8873046e+00, 2.7044941e+00, -9.1645762e-01, 3.3290417e-02, 8.1386449e-02, -2.5285091e-02, 2.473683e-03),
    11: (-0.940025459, 8.0764669e-02, -1.1531864e-01, 2.2727365e-01, -5.3212918e-01, 6.4187213e-01, -3.7395626e-01, 8.8965682e-02, 6.9465451e-03, -7.4771907e-03, 1.0942251e-03, -1.7027577e-05),
    12: (4.4993985, -1.4310577e-01, 7.9484691e-02, -7.5229978e-02, 1.464498e-01, -1.6465352e-01, 1.0506315e-01, -3.357135e-02, 1.7579609e-03, 2.0233015e-03, -5.5208622e-04, 4.4879942e-05),
    13: (-6.976805, -1.493931e-01, 1.0601661e-01, -3.0516148e-03, -3.1045859e-02, 1.400495e-02, 4.4882503e-04, -2.2819168e-03, 8.0408103e-04, -1.4562265e-04, 2.2134338e-05, -2.3804484e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9739978B2/example-4")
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
