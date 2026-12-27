"""US9671590B2/example-1: miniature camera lens, 5 elements, 3.885 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.885 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0, 3.885, None),  # 1: stop
    (1.55991, 0.64, (1.54488, 54.87)),
    (8.99307, 0.162, None),
    (-68.00613, 0.32, (1.63351, 23.63)),
    (4.72827, 0.376, None),  # 5
    (4.16258, 0.415, (1.54488, 54.87)),
    (17.24976, 0.521, None),
    (-4.25003, 0.419, (1.63351, 23.63)),
    (-5.66233, 0.074, None),
    (1.24948, 0.544, (1.54488, 54.87)),  # 10
    (0.90833, 0.567, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.34, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-17.563005, -9.315665e-03, 6.8677112e-01, -8.3010733e-01, 1.5587319e+00, -8.3277242e+00, 2.1950992e+01, -2.596335e+01, 7.9312283e+00, 8.0843651e+00, 2.3578492e+00, -1.6272391e+01, 9.8678892e+00, 4.2543055e-01, -1.3030601e+00),
    3: (-95.945267, 5.3452688e-03, -1.2771812e-01, 4.5184761e-01, -1.241299e+00, 7.6076277e-01, 2.9534247e+00, -5.7000033e+00, 1.2994379e+00, 4.3640177e+00, -2.7822758e+00, -9.1053177e-01, 6.4716974e-01, 4.339229e-01, -2.3715292e-01),
    4: (-1.91752496, 2.52108e-02, -3.1863205e-01, 5.6522072e-01, 4.4991762e-03, -2.2542346e+00, 2.4154933e+00, 5.070702e+00, -9.5965108e+00, -3.5591981e+00, 1.7155255e+01, -8.5725042e+00, -6.117569e+00, 6.9397336e+00, -1.7852751e+00),
    5: (-1.70332054, 4.0717722e-02, -3.7503054e-01, 1.1956866e+00, -2.2439481e+00, 1.8206815e+00, 1.602301e+00, -4.1227864e+00, 3.0390906e+00, -2.8474884e+00, 5.2759586e+00, -5.216331e+00, 1.8275321e+00, 4.7378423e-01, -3.9196321e-01),
    6: (-141.00364, -7.8678012e-02, 7.5961359e-01, -2.2362499e+00, 2.7437731e+00, -2.7964153e-01, -2.4000051e+00, -2.1532469e+00, 1.123027e+01, -1.095402e+01, 2.2098004e+00, 5.3790225e-01, 2.5421408e+00, -2.6311111e+00, 6.8296089e-01),
    7: (-0.00071518, 3.3157598e-02, -1.022492e-01, -1.4662191e-02, 2.4551509e-01, -7.4117267e-01, 1.2111541e+00, -1.8153487e+00, 1.7531053e+00, -3.4956635e-01, -4.2480231e-01, -7.7981451e-02, 1.3432176e-01, 1.8229e-01, -1.0945871e-01),
    8: (-67.128708, -2.6325577e-02, 4.776628e-01, -8.7082758e-01, 1.1277945e+00, -7.503301e-01, -3.4688858e-01, 6.4311663e-01, -1.0948005e-01, -1.9382824e-01, 2.2966933e-01, -2.4829162e-01, 1.6972793e-01, -5.9588467e-02, 9.4995395e-03),
    9: (-10.3974402, -2.1298059e-01, -2.0709244e-01, 1.2196422e+00, 1.2862826e+00, -8.0219147e+00, 1.2582168e+01, -9.9304099e+00, 2.8036403e+00, 1.9162612e+00, -1.8505842e+00, 2.3626104e-01, 3.2879103e-01, -1.5996992e-01, 2.2544132e-02),
    10: (-50.691843, 3.0433055e-01, -6.7710927e-01, -2.4116343e-01, 1.5196922e+00, -1.4168644e+00, 4.3931737e-01, -1.8405498e-01, 2.8898581e-01, -1.3603927e-01, -9.5422991e-03, 2.6766154e-02, -1.3635445e-02, 4.7231926e-03, -7.2578477e-04),
    11: (-3.9753541, 1.7624424e-01, -1.3314159e+00, 2.6516925e+00, -2.996979e+00, 1.7907063e+00, -3.5995046e-02, -7.9297113e-01, 5.4611529e-01, -1.2791104e-01, 1.8647706e-03, -1.2074949e-02, 1.233319e-02, -3.6794777e-03, 3.7338118e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671590B2/example-1")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
