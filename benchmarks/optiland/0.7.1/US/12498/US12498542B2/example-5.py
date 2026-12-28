"""US12498542B2/example-5: wide-angle lens, 11 elements, 10.36 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.36 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.6884, 2.6649, (1.61997, 63.88)),  # 1
    (14.4739, 1.3747, None),
    (99.6762, 1.0, (1.8208, 42.71)),
    (13.0726, 1.4497, None),
    (10.1039, 3.2535, (1.92286, 18.9)),  # 5
    (10.471, 3.2181, None),
    (-1110.4407, 1.0822, (1.7725, 49.5)),
    (24.3987, 0.2682, None),
    (17.2749, 3.3779, (1.92119, 23.96)),
    (12.0239, 3.8113, (1.61772, 49.81)),  # 10
    (-12.2746, 1.093, None),
    (INF, 0.5352, None),  # 12: stop
    (12.6742, 2.5573, (1.98613, 16.48)),
    (10.4255, 1.3222, (1.6393, 44.87)),
    (14.4144, 0.8473, None),  # 15
    (-37.1891, 1.8379, (1.85135, 40.1)),
    (-9.4282, 0.5194, None),
    (-8.2168, 1.8501, (1.69895, 30.05)),
    (34.863, 5.0233, (1.755, 52.32)),
    (-11.5008, 15.5361, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-4.3656718, 9.106877e-04, 4.2736945e-04, 4.9040643e-04, -1.645445e-04, 1.7410842e-05, -4.0959597e-07, -1.4926052e-08, -4.4868906e-09, 4.2018281e-10, -2.4413756e-11, 9.5971157e-12, -1.3267183e-12, 7.3085635e-14, -1.4961786e-15),
    4: (0.411909, 1.0044266e-03, 1.3144063e-03, -4.5680656e-04, 3.9404907e-04, -1.4249505e-04, 2.3242054e-05, -1.565331e-06, -2.4836896e-08, 1.3589104e-08, -2.3121069e-09, 3.428451e-10, -3.0035813e-11, 1.3028243e-12, -2.0814677e-14),
    7: (2.1183955, 1.8062847e-04, -1.4369068e-04, -9.7235763e-05, 2.8131202e-05, -2.0188794e-06, -6.4134441e-07, 7.4078682e-09, 2.2753789e-08, -2.3867979e-09, 2.3154764e-09, -8.7308161e-10, 1.3030082e-10, -9.0865739e-12, 2.5427438e-13),
    8: (-3.2993387, 3.7804067e-05, 1.167217e-04, -3.6066366e-04, 1.6161486e-04, -2.7413602e-05, -3.1057989e-06, 1.5762176e-06, -5.3662471e-08, -3.7585864e-08, 4.9715936e-09, -6.7055522e-11, -1.0407049e-11, -2.8368469e-12, 3.3807144e-13),
    16: (5.7408567, -3.543648e-04, 5.6099319e-04, -2.7923145e-04, 1.0504048e-04, -1.7008899e-05, -5.2800121e-07, 6.0803311e-07, 1.1307435e-08, -9.6430631e-09, -5.5383417e-09, 1.5169017e-09, -1.069699e-10, 1.5915821e-11, -2.6998451e-12),
    17: (0.18744, 2.1477612e-04, 7.5060755e-06, 2.0965275e-04, -1.1253216e-04, 3.8953201e-05, -5.9063021e-06, 7.0957684e-09, 1.0565156e-07, -1.3295764e-09, -7.3494175e-10, -3.3927709e-10, 8.0285344e-11, -1.9046189e-12, -3.5758042e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-5")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
