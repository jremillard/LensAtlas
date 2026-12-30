"""Projection system with a convex mirror in front, 17 lenses, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.7839197473, -0.004341827903599, 0.00182924575584, 1.291047286874e-05, -0.0001108859251771, 9.059506643476e-06, 2.77097840672e-06, -3.797627075358e-07, -3.343033968177e-08, 7.203245123049e-09, 1.442935805614e-10, -7.608539342743e-11, 9.689331735534e-13, 4.617426506421e-13, -1.471346529729e-14, -1.507608577485e-15, 6.686449212043e-17, 2.054527134787e-18, -1.092036209438e-19),
    2: (59.6821981153, 0.1448721493606, -0.3070782880551, 0.1983910595424, -0.01649437721294, -0.04938781697419, 0.02217626852854, 0.004051027313216, -0.005107500163568, 0.0005098474964263, 0.0005317671236562, -0.0001346820338054, -2.460226029956e-05, 1.152511790587e-05, 8.326763004966e-08, -4.548064934599e-07, 3.218664540818e-08, 6.973892844299e-09, -8.035053473472e-10),
    3: (0.77407854, 0.07697570427311, -0.1936088027004, 0.07932414977756, 0.06428465945657, -0.06550390327333, 0.00722161367472, 0.013277833216, -0.004165614362747, -0.00165735033183, 0.000824880154751, 0.0001146696454587, -8.738794303282e-05, -4.408054060731e-06, 5.494714354024e-06, 6.18336068118e-08, -1.874145465048e-07, 1.321411156651e-10, 2.709775444746e-09),
    12: (0.0, 0.0007923224850804, -0.008190537671986, -0.008802561671514, 0.01083210502923, -0.0004358224198836, -0.003730254459053, 0.001093864540618, 0.0006116416428856, -0.0003076676556809, -4.066780053954e-05, 4.003875885346e-05, -6.335355074396e-07, -2.784058043497e-06, 2.528089070731e-07, 1.000128015505e-07, -1.359908471247e-08, -1.46049384319e-09, 2.42757357964e-10),
    13: (0.0, 0.003985657349698, -0.01409362867373, -0.003267858713514, 0.00339856499708, 0.001333441075447, -0.001297132822934, -0.0003150184250885, 0.0004168073200925, -1.616408750062e-05, -6.042814559549e-05, 1.068100965984e-05, 4.103857547122e-06, -1.207474988208e-06, -1.00196876122e-07, 5.766780300067e-08, -1.71171080098e-09, -1.032034687061e-09, 9.122421200689e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.867, -5.2837, "mirror"),  # 1
    (-30.9222, -1.1083, 1.58313),
    (-4.2268, -3.7952, None),
    (3.2096, -2.4964, 1.80518),
    (7.4923, -0.0985, None),  # 5
    (-29.8298, -1.7026, 1.89286),
    (6.9028, -0.9736, None),
    (-11.7988, -2.3626, 1.6516),
    (4.6934, -0.4923, 1.84666),
    (-5.3549, -2.8263, 1.497),  # 10
    (7.5693, -0.9253, None),
    (9.7173, -1.6365, 1.58313),
    (4.2659, -0.4504, None),
    (-6.2569, -4.0893, 1.804),
    (-11.6497, -4.493, None),  # 15
    (3.7886, -0.4933, 1.51742),
    (-8.7425, -0.9132, None),
    (-19.0509, -2.3539, 1.8061),
    (6.7866, -5.6993, None),
    (-6.4165, -2.5675, 1.71299),  # 20
    (6.0587, -0.4924, 1.80518),
    (27.1071, -0.0989, None),
    (-3.6005, -1.0973, 1.80518),
    (-2.2958, -1.788, None),
    (INF, -1.3642, None),  # 25
    (2.3844, -1.2793, 1.58144),
    (-8.4711, -2.0169, 1.497),
    (5.072, -0.1891, None),
    (56.4439, -2.1449, 1.497),
    (5.5143, -0.0981, None),  # 30
    (-17.1658, -1.3477, 1.6968),
    (29.2382, -1.9776, None),
    (INF, -9.1168, 1.63854),
    (INF, -2.71, None),
    (INF, -0.5421, 1.51633),  # 35
    (INF, 8.34815e-05, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10466578B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
