"""Projection system with a convex mirror in front, 17 lenses, f/2. Optiland 0.7.1.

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
    1: (-0.6468482177, -0.001501030404624, 0.0009768646107915, -3.361988060752e-05, -5.4776624179e-05, 5.240918419781e-06, 1.229918705327e-06, -1.77401520067e-07, -1.321446959589e-08, 2.939507476279e-09, 4.888399941398e-11, -2.77038494695e-11, 3.497668158758e-13, 1.514847884985e-13, -4.557796049357e-15, -4.480740506852e-16, 1.863726845198e-17, 5.550148460603e-19, -2.759145250815e-20),
    2: (106.7727987217, 0.132776567158, -0.3691811030265, 0.2401787218822, -0.004562025809181, -0.07050492972831, 0.02425592962243, 0.008767850018532, -0.006369154908479, 6.997837199031e-06, 0.0007451091518193, -0.0001138175774985, -4.189962500117e-05, 1.199552949259e-05, 7.593482102834e-07, -5.225606853583e-07, 2.294805043587e-08, 8.564793616683e-09, -8.532013360197e-10),
    3: (0.0896660768, 0.1131913510215, -0.352522391358, 0.179110932433, 0.1165803153364, -0.1579114897989, 0.01948030697406, 0.04266429793852, -0.01312795776927, -0.006883554193968, 0.002994717431046, 0.0006496764146345, -0.0003631324101141, -3.636598191804e-05, 2.548276552361e-05, 1.062749726204e-06, -9.609789941744e-07, -1.272047581428e-08, 1.520987579422e-08),
    12: (0.0, 0.002227492911325, -0.00406387659279, -0.01809673199911, 0.01230988827127, 0.003776167347919, -0.005939568396606, 0.0004744229716872, 0.001321466503168, -0.0003503591891641, -0.0001404436555611, 6.185277953832e-05, 5.810197796232e-06, -5.259712360923e-06, 1.462856178957e-07, 2.224591683839e-07, -2.063563759948e-08, -3.754854257202e-09, 4.986968961128e-10),
    13: (0.0, 0.002538013673743, -0.01091035753319, -0.005418878143466, 0.001687216398111, 0.003002681191533, -0.001140765516621, -0.000852391693508, 0.0005103860653863, 5.793545428653e-05, -8.614487714219e-05, 6.794921015464e-06, 6.773547736541e-06, -1.28704586529e-06, -2.233404545603e-07, 7.335655212592e-08, 3.966046920239e-11, -1.466292871897e-09, 1.112789844347e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.4964, -4.5505, "mirror"),  # 1
    (-41.3373, -0.6538, 1.53158),
    (-3.3397, -4.6797, None),
    (2.9832, -3.6313, 1.80518),
    (7.1597, -0.4994, None),  # 5
    (-25.9719, -2.1383, 1.89286),
    (8.7961, -0.9493, None),
    (-12.1924, -1.9662, 1.6516),
    (5.7704, -0.456, 1.84666),
    (-5.1477, -2.6631, 1.53775),  # 10
    (7.3726, -1.8049, None),
    (4.9313, -0.9909, 1.51007),
    (4.1793, -3.3856, None),
    (-7.172, -2.2312, 1.8),
    (-115.9821, -3.8185, None),  # 15
    (5.2549, -0.5446, 1.58913),
    (-7.813, -2.4791, None),
    (-51.457, -2.3199, 1.7725),
    (7.2478, -5.9148, None),
    (-7.5632, -2.095, 1.788),  # 20
    (6.969, -0.3337, 1.84666),
    (46.6481, -1.9306, None),
    (-2.4901, -0.6822, 1.80518),
    (-1.8379, -0.8267, None),
    (INF, -1.376, None),  # 25
    (2.2231, -0.7962, 1.62588),
    (-7.9627, -1.3216, 1.497),
    (4.0139, -0.1053, None),
    (92.7904, -1.7392, 1.497),
    (4.0283, -0.2435, None),  # 30
    (-9.5845, -0.9962, 1.72916),
    (152.3456, -2.7026, None),
    (INF, -5.8646, 1.51633),
    (INF, 0.000122685, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10466578B2/example-1")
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
