"""US9810889B2/example-1: zoom lens, 14 elements, 18.56 to 53.46 mm, f/2.89 to 4.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d23
    1: (18.56, 2.89, 0.6, 13.8, 3.82, 3.3),
    2: (31.5, 3.52, 12.5, 6.91, 1.98, 12.03),
    3: (53.46, 4.13, 25.01, 1.58, 1.52, 20.41),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 2.8680435e-04, -3.96069e-04, 9.6790033e-05, -1.0299938e-05, -4.7183893e-08, 4.883062e-08, 2.8165954e-09, -7.8456146e-11, -1.9153122e-11, -1.6490387e-12, -2.8876807e-14, -3.170283e-15, -7.1431744e-16, -4.2397046e-17, -1.1404544e-17, 5.7084738e-18, 5.491133e-19, -7.6120916e-20),
    7: (0.0, 1.4710535e-05, -2.5234353e-04, 4.6561754e-05, -1.8863447e-06, -6.6117816e-07, 8.2982647e-09, 8.5750395e-09, 6.6105996e-10, -2.5092683e-11, -1.1264706e-11, -1.2106212e-12, -1.1330751e-14, 1.2237835e-14, 1.9833659e-15, 9.1340677e-17, -1.8548064e-17, -3.0052754e-18, 2.3872349e-19),
    11: (0.0, 7.3438711e-05, -9.4826486e-05, 4.8179429e-05, -8.0733758e-06, -1.8747216e-06, 9.2289795e-07, -1.0322294e-07, 2.4327727e-09, -9.9236793e-10, 1.2442535e-11, 3.1439069e-11, 3.7267059e-12, -3.3950388e-13, -7.3787814e-14, -1.5506159e-14, 1.7800306e-16, 6.1454204e-16, -4.131458e-17),
    12: (0.0, 1.535052e-04, -1.123451e-05, -2.7955827e-05, 2.5344483e-05, -5.7895894e-06, 2.7149949e-07, -7.7087474e-09, 1.9673684e-08, -3.2960969e-10, -4.97958e-10, -7.1976033e-11, 7.4278993e-12, 6.0588979e-12, -8.0903072e-13, -1.577463e-14, -1.1585061e-15, 1.3703794e-15, -8.5615323e-17),
    19: (0.0, 1.2573913e-04, -1.3483498e-04, 4.5494707e-05, -7.5505829e-06, 5.5708415e-07, -7.0799306e-08, 2.4324572e-08, -2.5318801e-09, 3.116356e-11, -2.5903722e-11, 5.8337715e-12, -9.3756335e-14, -3.8335644e-14, 2.229514e-15, 2.0027372e-17, -1.9289346e-18, -9.9096954e-19, 6.9998913e-20),
    20: (0.0, 1.1028933e-04, -4.2533206e-05, 1.829678e-05, -4.0469416e-06, 1.1053299e-06, -1.8753429e-07, 7.5019091e-09, 7.7102039e-10, 3.052852e-10, -4.8459994e-11, -2.5038094e-12, -2.2579873e-13, 1.8387367e-13, -1.3190284e-14, -8.0764066e-17, 6.5915836e-18, 1.4602602e-18, -3.2280458e-20),
}  # fmt: skip


def rows(d3, d9, d18, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (51.5416, 1.35, (1.92286, 18.9)),  # 1
        (35.07, 6.59, (1.83481, 42.73)),
        (209.5025, d3, None),
        (125.0732, 1.0, (1.62041, 60.29)),
        (10.6516, 7.0, None),  # 5
        (-135.8461, 1.05, (1.69098, 52.95)),
        (35.9134, 0.1, None),
        (28.4414, 2.2, (1.92286, 18.9)),
        (82.7316, d9, None),
        (INF, 1.3, None),  # 10: stop
        (20.0172, 2.8, (1.80348, 40.44)),
        (-112.9886, 0.41, None),
        (-46.0437, 0.7, (1.6727, 32.1)),
        (16.782, 4.01, (1.497, 81.54)),
        (-16.782, 2.3, None),  # 15
        (-25.3157, 2.2, (1.883, 40.76)),
        (-12.684, 0.71, (1.6393, 44.87)),
        (37.9929, d18, None),
        (26.9327, 4.0, (1.69098, 52.95)),
        (-29.4415, 3.8, None),  # 20
        (-143.2379, 0.8, (1.834, 37.16)),
        (17.989, 2.92, (1.48749, 70.23)),
        (52.455, d23, None),
        (56.9749, 3.7, (1.762, 40.1)),
        (-260.0272, 11.83, None),  # 25
        (INF, 2.85, (1.5168, 64.2)),
        (INF, 2.42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9810889B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
