"""US10996445B2/example-1: camera lens, 11 elements, 35.166 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 35.166 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.60207, 2.4, (1.95906, 17.47)),  # 1
    (23.11175, 6.08, None),
    (91.66686, 2.4, (1.43875, 94.66)),
    (30.59561, 2.5, None),
    (33.38914, 4.38, (1.58313, 59.42)),  # 5
    (39.47382, 6.8, None),
    (42.48762, 6.75, (2.00272, 19.32)),
    (439.97431, 4.002, None),
    (-60.29184, 3.16, (1.59551, 39.23)),
    (37.80471, 5.4, (1.8707, 40.73)),  # 10
    (-66.30143, 4.74, None),
    (INF, 9.3, None),  # 12: stop
    (-20.13418, 2.4, (1.71736, 29.51)),
    (46.79875, 6.01, (1.62041, 60.37)),
    (-27.26968, 0.3, None),  # 15
    (58.32567, 8.5, (1.58313, 59.42)),
    (-29.83305, 1.89, None),
    (-91.02783, 3.03, (1.673, 38.15)),
    (34.75436, 8.91, (1.55032, 75.5)),
    (-1020.11005, 36.564, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    5: (0.0, 1.9108902e-05, -6.569636e-07, 6.644714e-08, 9.5686101e-10, -9.0535875e-11, -7.2528545e-12, 2.0308526e-13, 2.207981e-14, 1.2975447e-15, 9.1405098e-17, -2.2287682e-18, -5.6941327e-19, 1.7124989e-20, -7.5930697e-22, -4.0627671e-23, 2.1453597e-24, 3.0957365e-25),
    6: (0.0, 9.4867414e-06, 9.3518429e-07, -7.6229283e-08, 4.8103767e-09, 1.9980153e-11, -4.2630287e-12, -1.5833153e-13, -2.691809e-15, 1.2200426e-15, 6.9243203e-17, 1.3961612e-17, -7.7610347e-20, -1.2543219e-21, -1.2558045e-21, -3.0196828e-22, -2.0306777e-23, 2.7576274e-24),
    16: (0.0, 8.9815326e-07, 5.5800197e-08, -4.2740512e-09, 4.2285581e-09, -9.3166217e-11, -6.4390945e-12, 7.464979e-13, -6.8190266e-15, -4.8698015e-16, -5.5859434e-18, -5.2429182e-18, 2.9262877e-19, 4.6954749e-20, -7.4301837e-22, -6.6576677e-23, -9.0990051e-25, 6.3096388e-26),
    17: (0.0, 1.8727691e-05, -1.4860859e-06, 2.072831e-07, -9.1907505e-09, -3.1722782e-10, 6.2125798e-11, -1.2012253e-12, -7.2502082e-14, 4.2494414e-15, -3.2100895e-17, 2.667993e-18, -1.5465349e-19, -1.1659948e-20, -5.0538731e-22, 4.1137382e-23, -1.9390471e-24, 5.2842225e-25),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10996445B2/example-1")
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
