"""US11112580B2/embodiment-8: miniature camera lens, 8 elements, 6.65 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.65 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.82, None),  # 1: stop
    (2.835, 1.184, (1.545, 56.1)),
    (17.804, 0.035, None),
    (9.914, 0.3, (1.65, 20)),
    (5.146, 0.437, None),  # 5
    (INF, 0.223, None),
    (16.61, 0.311, (1.679, 18.4)),
    (11.309, 0.077, None),
    (INF, 0.077, None),
    (INF, 0.621, (1.544, 56)),  # 10
    (-15.298, 0.121, None),
    (40.687, 0.4, (1.555, 46)),
    (25.121, 0.397, None),
    (26.933, 0.536, (1.555, 46)),
    (33.695, 0.163, None),  # 15
    (2.681, 0.526, (1.544, 56)),
    (4.496, 1.075, None),
    (-12.192, 0.637, (1.534, 55.9)),
    (4.187, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.014991, -1.4245e-03, 2.3396e-03, -1.5826e-03, 6.3938e-04, -1.5463e-04, 2.1858e-05, -1.638e-06, 0.0, 0.0),
    3: (7.9615, -1.6097e-02, 1.4517e-02, -6.2478e-03, 1.3888e-03, -1.4083e-04, 3.2842e-06, 0.0, 0.0, 0.0),
    4: (3.6768, -2.0079e-02, 1.5008e-02, -5.1606e-03, 8.4282e-04, -1.2188e-05, -3.8244e-06, 0.0, 0.0, 0.0),
    5: (0.13382, -6.8773e-03, 6.489e-03, -4.1447e-03, 2.2948e-03, -7.0585e-04, 9.6567e-05, 0.0, 0.0, 0.0),
    7: (17.886, -2.149e-02, -7.5978e-03, 6.9569e-03, -4.6608e-03, 1.4447e-03, -1.5213e-04, 0.0, 0.0, 0.0),
    8: (10.301, -1.1518e-02, -1.9113e-02, 1.908e-02, -1.0813e-02, 3.0129e-03, -3.2422e-04, 5.511e-06, 0.0, 0.0),
    10: (0.0, 1.6537e-02, -3.8282e-02, 3.8052e-02, -2.0622e-02, 5.8433e-03, -8.0422e-04, 4.2632e-05, 0.0, 0.0),
    11: (-72.815, 6.2116e-02, -9.924e-02, 7.0391e-02, -2.8902e-02, 6.6988e-03, -8.1813e-04, 4.1571e-05, 0.0, 0.0),
    12: (0.0, 8.6859e-02, -1.1564e-01, 6.9753e-02, -2.3951e-02, 4.3419e-03, -3.5178e-04, 7.2031e-06, 0.0, 0.0),
    13: (-90.0, 3.4946e-02, -4.0556e-02, 1.4257e-02, -8.9759e-04, -1.0398e-03, 3.4251e-04, -4.1629e-05, 1.7994e-06, 0.0),
    14: (0.0, 1.074e-02, 2.9219e-03, -1.12e-02, 6.1241e-03, -1.7376e-03, 2.7483e-04, -2.3079e-05, 8.094e-07, 0.0),
    15: (90.0, -3.2275e-02, 1.7984e-02, -8.8735e-03, 2.0518e-03, -8.1006e-05, -6.6494e-05, 1.5507e-05, -1.4183e-06, 4.8398e-08),
    16: (-1.0, -2.5813e-02, -3.8641e-03, 1.1017e-03, -6.8258e-04, 2.9536e-04, -6.425e-05, 7.269e-06, -4.0842e-07, 8.97e-09),
    17: (0.0, 2.0653e-02, -2.1548e-02, 5.2698e-03, -7.3945e-04, 5.8091e-05, -1.8734e-06, -4.2281e-08, 4.8064e-09, -1.0123e-10),
    18: (0.0, -4.2164e-02, 7.0165e-03, -1.9398e-03, 5.0392e-04, -7.1329e-05, 5.7023e-06, -2.63e-07, 6.5748e-09, -6.9286e-11),
    19: (-0.75089, -4.3321e-02, 7.8962e-03, -1.5999e-03, 2.4883e-04, -2.4269e-05, 1.4224e-06, -4.8429e-08, 8.7479e-10, -6.3964e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11112580B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
