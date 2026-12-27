"""US9285565B2/example-5: miniature camera lens, 5 elements, 3.678 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.678 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.45606, 0.591, (1.54488, 54.87)),
    (-15.98841, 0.098, None),
    (-3.01889, 0.257, (1.6335, 23.62)),
    (38.73351, 0.167, None),  # 5
    (2.77785, 0.26, (1.6335, 23.62)),
    (2.56404, 0.493, None),
    (-3.74373, 0.697, (1.54488, 54.87)),
    (-1.08733, 0.423, None),
    (-40.0151, 0.27, (1.54488, 54.87)),  # 10
    (1.29558, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.476, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-2.4180508, -7.5211705e-02, -2.1251679e+00, 2.7391583e+01, -1.1791393e+02, 2.3220007e+02, -1.1741309e+02, -3.797922e+02, 7.5133849e+02, -3.142325e+02, -5.634481e+02, 8.6182555e+02, -4.7820162e+02, 1.0043719e+02),
    3: (8.9746451, -6.3813358e-02, 2.1328971e+00, -1.2702976e+01, 4.3203448e+01, -8.8735905e+01, 8.9709502e+01, 1.960799e+01, -1.6030843e+02, 1.5369653e+02, -1.4861905e+01, -6.4780425e+01, 4.0184962e+01, -7.1332486e+00),
    4: (-28.920396, 4.4415634e-01, -8.6568427e-01, 5.6079672e+00, -3.0291536e+01, 8.7462764e+01, -1.2710565e+02, 4.1670149e+01, 1.3909071e+02, -1.7014603e+02, -3.7307421e+01, 2.0550799e+02, -1.5143285e+02, 3.7554984e+01),
    5: (-11.000009, 8.0166023e-02, 1.8268982e+00, -5.1022353e+00, 6.3470562e+00, -2.397905e+01, 1.0976233e+02, -2.4107925e+02, 2.5846838e+02, -9.6940944e+01, -6.331792e+01, 7.9310735e+01, -2.7346197e+01, 2.1147491e+00),
    6: (-9.5877685, -1.5910779e-01, 2.2253446e-01, 5.375079e+00, -4.2013798e+01, 9.5081562e+01, 1.8436631e+01, -3.9800054e+02, 5.3714506e+02, -2.2629747e+01, -3.5838589e+02, -1.2265521e+01, 3.3076677e+02, -1.5422688e+02),
    7: (1.4379309, -4.0634011e-01, 1.9185811e+00, -6.978686e+00, 2.0135166e+01, -5.0205393e+01, 7.9883236e+01, -4.2688602e+01, -5.6777262e+01, 6.2130116e+01, 7.5269869e+01, -1.6102566e+02, 1.0089999e+02, -2.2279552e+01),
    8: (-3.3885361, -3.7693029e-01, 5.0111924e+00, -2.6803313e+01, 7.078816e+01, -9.4549041e+01, 4.8102803e+01, 1.2634469e+01, 3.5325571e+00, -4.294707e+01, 1.5165252e+01, 2.9603215e+01, -2.6786288e+01, 6.5850181e+00),
    9: (-0.68071303, 3.6564096e-01, -1.1564771e+00, 3.6611389e+00, -1.0577987e+01, 2.1869735e+01, -2.7625184e+01, 1.7558467e+01, 1.5720321e-01, -8.0554163e+00, 4.4331679e+00, -4.511306e-02, -6.5174105e-01, 1.5633364e-01),
    10: (-10.9975061, -4.3401328e-01, -7.7073874e-02, 1.3905956e+00, -1.8817012e+00, 9.5350123e-01, 5.5240464e-01, -1.5610039e+00, 1.4435637e+00, -6.4497097e-01, 7.664208e-02, 4.9164334e-02, -2.0490734e-02, 2.3762143e-03),
    11: (-1.22141826, -8.0341903e-01, 7.2569203e-01, 1.5274662e-01, -6.8706079e-01, 5.9003604e-01, -2.7944378e-01, -6.653023e-04, 1.1555031e-01, -6.8264715e-02, 4.5537747e-03, 9.3477641e-03, -3.4793102e-03, 3.8881891e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285565B2/example-5")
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
