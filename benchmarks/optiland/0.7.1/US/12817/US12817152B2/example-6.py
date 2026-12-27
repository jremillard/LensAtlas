"""US12817152B2/example-6: camera lens, 10 elements, 48.831 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 48.831 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.95485, 1.01, (1.80809, 22.76)),  # 1
    (11.59724, 3.316, (1.883, 39.22)),
    (31.69347, 1.5, None),
    (INF, 2.114, None),  # 4: stop
    (-1678.73867, 1.065, (1.801, 34.97)),  # 5
    (9.62524, 4.292, (1.497, 81.54)),
    (-126.61997, 0.5, None),
    (34.13778, 2.983, (1.95375, 32.32)),
    (-283.4926, 1.182, (1.51633, 64.14)),
    (30.96218, 7.723, None),  # 10
    (-10.88117, 1.661, (1.51633, 64.06)),
    (-17.92363, 1.131, None),
    (897.87364, 3.319, (1.7305, 53.94)),
    (-75.71851, 2.37, None),
    (-33.3435, 1.204, (1.51742, 52.15)),  # 15
    (-125.09035, 0.5, None),
    (-16225.4296, 3.969, (2.001, 29.13)),
    (-115.23079, 10.142, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    11: (0.0, -1.3994655e-04, 4.6533138e-05, -3.9047817e-06, -1.3418143e-07, 2.8957951e-08, 2.4140054e-09, -8.4851446e-11, -2.4597299e-11, -2.1919797e-12, 1.3156984e-13, 1.52098e-14, 1.0550449e-15, 3.0459991e-17, 3.9533613e-18, -6.6866907e-19, -2.8278068e-19, 2.5393701e-20),
    12: (0.0, -8.7563548e-05, 2.571845e-05, -1.7826894e-06, -3.8665031e-08, 7.5564155e-09, 3.5648402e-10, -3.8389741e-11, 7.3001544e-13, -1.5562517e-13, -5.0512171e-15, 9.5103582e-16, 1.3470143e-16, 5.7117142e-18, -4.6211786e-19, -8.9956948e-20, -5.479273e-21, 6.79237e-22),
    13: (0.0, -5.3730347e-06, -7.7178139e-07, -4.6842481e-08, 2.7222574e-09, 2.8254611e-11, 3.72879e-12, 2.3855341e-13, 9.190375e-15, 3.0004441e-16, 2.3698342e-18, -2.4466923e-18, -1.4234212e-19, -4.0260751e-21, 7.2994597e-23, 8.3490061e-24, 1.3096628e-24, -9.1176197e-26),
    14: (0.0, -8.6223667e-06, -3.9311737e-07, -3.2060723e-08, -7.3803224e-10, -7.433638e-12, 1.4370809e-12, 1.5291656e-13, -5.4837675e-15, -1.8630509e-16, 1.1850329e-17, 1.7396894e-18, 2.0147564e-19, 9.9236976e-21, 6.0959484e-23, -1.0247438e-23, -1.4535104e-24, -1.2744508e-25),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12817152B2/example-6")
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
