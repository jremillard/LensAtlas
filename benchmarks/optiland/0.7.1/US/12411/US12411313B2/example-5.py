"""US12411313B2/example-5: wide-angle lens, 17 elements, 14.42 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 14.42 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (-157.7441, 2.3, (1.51633, 64.06)),  # 1
    (25.196, 8.3862, None),
    (50.8833, 0.9, (1.497, 81.61)),
    (25.5907, 6.9435, None),
    (-23.2356, 0.97, (1.497, 81.61)),  # 5
    (248.6657, 3.7806, (1.95375, 32.32)),
    (-31.6116, 0.9838, None),
    (-21.9452, 0.89, (1.7552, 27.51)),
    (57.417, 2.7977, (1.8707, 40.73)),
    (-61.3204, 0.1041, None),  # 10
    (124.7058, 1.9887, (1.80139, 45.45)),
    (-88.4889, 3.0002, None),
    (INF, 9.0508, None),  # 13: stop
    (-55.3666, 0.97, (1.48703, 57.43)),
    (26.405, 4.9348, (1.67092, 57.95)),  # 15
    (-88.1447, 3.3306, None),
    (20.3469, 8.5696, (1.497, 81.61)),
    (-23.8473, 1.0, (2.00069, 25.46)),
    (-47.3196, 0.1679, None),
    (62.3864, 3.3394, (1.98613, 16.48)),  # 20
    (-80.1012, 0.3993, None),
    (52.4934, 4.0565, (1.437, 95.1)),
    (-39.0659, 0.9, (1.96521, 16.74)),
    (54.4328, 2.0571, None),
    (3025.3303, 1.32, (1.68948, 31.02)),  # 25
    (392.1354, 3.0002, None),
    (-333.1057, 1.0, (2, 18.46)),
    (287.5773, 1.8988, (1.69847, 56.58)),
    (-127.3945, 8.0, None),
    (INF, 2.85, (1.5168, 64.2)),  # 30
    (INF, 1.0907, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, 0.0, 4.4926496e-04, -7.6891954e-05, 4.761003e-06, 5.5287521e-07, -1.0491686e-07, 7.8479885e-10, 8.107062e-10, -3.4570442e-11, -3.1503037e-12, 2.2132219e-13, 5.5783257e-15, -6.7845101e-16, 3.1413499e-20, 1.0431724e-18, -1.4088706e-20, -6.4483166e-22, 1.4074486e-23),
    2: (0.0, 0.0, 3.7008429e-04, -1.7311563e-05, -9.1262583e-06, 1.4689451e-06, 1.0120342e-07, -3.4118673e-08, -3.4216821e-11, 4.0826937e-10, -1.0689793e-11, -2.8151674e-12, 1.1405311e-13, 1.1282119e-14, -5.5422501e-16, -2.4437917e-17, 1.3364178e-18, 2.2135471e-20, -1.2942039e-21),
    11: (0.0, 5.0339475e-20, 9.7391916e-06, 5.8801832e-06, -1.8414009e-06, 2.2724255e-07, 1.48498e-08, -1.3099939e-08, 1.8298819e-09, 1.6642984e-10, -5.8940659e-11, 1.0063437e-12, 7.4968996e-13, -4.1556333e-14, -4.2542765e-15, 3.5142427e-16, 7.0384474e-18, -9.9435487e-19, 1.345172e-20),
    12: (0.0, 2.013579e-20, 2.6478492e-05, -4.8340066e-06, 1.2255998e-06, 1.8714357e-07, -1.2342297e-07, 4.477343e-09, 4.2754283e-09, -4.0733063e-10, -7.2916099e-11, 1.0239875e-11, 5.828164e-13, -1.2633836e-13, -7.8288263e-16, 7.8008534e-16, -1.6751916e-17, -1.9246965e-18, 7.4451508e-20),
    25: (0.0, 1.1655173e-19, -1.6721549e-04, 2.8151968e-05, 2.4572773e-06, -2.2746234e-06, 7.5439551e-08, 7.634494e-08, -5.563774e-09, -1.477354e-09, 1.4344527e-10, 1.7220763e-11, -1.9861654e-12, -1.1750983e-13, 1.5520313e-14, 4.2388306e-16, -6.4026956e-17, -6.0456746e-19, 1.0758596e-19),
    26: (0.0, -3.1279762e-18, -2.9201818e-05, 7.3417678e-06, -2.4051081e-06, 1.5241439e-06, -2.5014137e-07, -6.70926e-08, 1.9753999e-08, 6.6197348e-10, -5.5963268e-10, 1.9910887e-11, 7.5532474e-12, -5.8889432e-13, -4.3380413e-14, 5.7083489e-15, 6.907367e-18, -1.9630528e-17, 6.1809969e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411313B2/example-5")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))
