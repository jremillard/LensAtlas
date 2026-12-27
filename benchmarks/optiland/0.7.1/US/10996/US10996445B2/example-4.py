"""US10996445B2/example-4: camera lens, 12 elements, 35.642 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 35.642 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.175, 2.4, (1.95906, 17.47)),  # 1
    (22.90474, 6.08, None),
    (231.31623, 2.4, (1.497, 81.54)),
    (28.75249, 2.5, None),
    (44.35642, 4.38, (1.72903, 54.04)),  # 5
    (100.97491, 6.8, None),
    (50.93158, 6.75, (2.00272, 19.32)),
    (-2018.33962, 3.68, None),
    (-108.54215, 3.16, (1.51601, 52)),
    (28.04288, 5.4, (1.79359, 48.64)),  # 10
    (-98.5473, 4.74, None),
    (INF, 9.3, None),  # 12: stop
    (-22.2349, 2.4, (1.82404, 23.8)),
    (49.35168, 6.01, (1.66849, 58.08)),
    (-34.99728, 0.3, None),  # 15
    (79.28733, 8.5, (1.85399, 37.89)),
    (-31.63396, 1.89, None),
    (-80.98494, 3.03, (1.91149, 36.85)),
    (46.44778, 8.91, (1.497, 81.54)),
    (-39.69266, 2.401, (1.51601, 64.38)),  # 20
    (-91.70699, 34.781, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    5: (0.0, 5.3401552e-06, 3.4823209e-09, 3.345931e-09, 2.8880452e-10, -4.0610236e-11, -3.0639617e-12, -8.5449711e-14, 3.2670451e-15, -1.824633e-16, 5.3310882e-17, 2.2140009e-19, -1.7422626e-19, 2.8449625e-20, -1.2085832e-21, -2.8987972e-23, -9.449025e-25, 8.1812865e-26),
    6: (0.0, -1.6434892e-06, 6.8440705e-07, -5.883412e-08, 9.8004507e-10, 4.730292e-12, -3.2483883e-13, -2.3236705e-13, -4.6186349e-15, -2.8223096e-16, 8.4943904e-17, 1.0854733e-18, -2.0770999e-20, -5.3538616e-21, 6.8416807e-22, -4.7323047e-23, -3.5259595e-24, 1.3875132e-25),
    16: (0.0, -2.4649576e-06, -1.6863079e-07, 1.3063035e-09, 3.6563517e-09, -1.9601357e-10, -9.6544084e-12, 9.1451802e-13, 8.9903231e-15, -3.23317e-16, -2.7500892e-17, -1.932188e-18, 6.1443995e-20, 1.2218962e-20, -7.9736015e-22, -3.3927899e-23, -6.1458408e-25, 2.0088576e-25),
    17: (0.0, 1.193298e-05, -1.3454293e-06, 1.8550949e-07, -8.730726e-09, -3.6318575e-10, 5.8428152e-11, -1.2477178e-12, -8.9637154e-14, 3.3589664e-15, -1.4240688e-17, 9.8939011e-18, -2.4790639e-20, -1.4729644e-20, -7.5690734e-22, -1.0874565e-23, -3.5862672e-24, 3.2275209e-25),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10996445B2/example-4")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
