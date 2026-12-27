"""US12681273B2/embodiment-7: wide-angle lens, 7 elements, 2.66 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 2.66 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.1126, 0.784, (1.767, 49.2)),  # 1
    (2.0509, 1.406, None),
    (-100.1296, 0.691, (1.671, 19.5)),
    (9.5954, 0.365, None),
    (INF, -0.075, None),  # 5
    (68.3878, 1.497, (1.642, 22.5)),
    (-12.6786, 0.326, None),
    (INF, 0.1, None),  # 8: stop
    (-32.8637, 1.354, (1.693, 53)),
    (-3.7189, 0.865, None),  # 10
    (INF, 0.0, None),
    (4.0342, 2.014, (1.545, 56)),
    (-3.7694, 0.25, None),
    (-3.3714, 0.5, (1.671, 19.5)),
    (7.3845, 0.169, None),  # 15
    (3.5738, 2.104, (1.545, 56)),
    (10.9188, 0.4, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.195, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (90.0, 1.570416e-02, 3.062983e-03, -4.923495e-03, 2.734608e-03, -9.003492e-04, 1.541518e-04, -1.082437e-05),
    4: (37.1461, 4.001321e-02, 1.729824e-02, -1.763711e-02, 1.32547e-02, -3.651437e-03, 3.567838e-06, 1.328074e-05),
    6: (90.0, 3.166678e-02, 9.011717e-03, -4.580473e-03, 4.625754e-03, -1.207252e-03, -8.783624e-05, 2.407269e-05),
    7: (0.227855, 2.884054e-02, -5.382115e-03, 6.41571e-03, -3.683275e-03, 4.75823e-04, 8.167232e-04, -2.931513e-04),
    9: (-61.2064, 1.487481e-02, -5.656471e-03, 6.896587e-04, -1.016213e-04, -5.781752e-18, 0.0, 0.0),
    10: (0.457886, -2.557562e-03, -1.826472e-03, 4.924758e-05, 2.433517e-05, -1.56126e-05, 0.0, 0.0),
    12: (-2.61697, 3.901606e-03, -1.723678e-03, 2.842909e-04, 2.005834e-04, -1.750423e-04, 5.016943e-05, -5.277057e-06),
    13: (-0.814951, -1.136565e-02, 2.051217e-03, 5.941852e-04, -2.373174e-04, -4.245718e-05, 2.740313e-05, -3.359081e-06),
    14: (-0.814951, -1.136565e-02, 2.051217e-03, 5.941852e-04, -2.373174e-04, -4.245718e-05, 2.740313e-05, -3.359081e-06),
    15: (6.17636, -1.180368e-04, 1.491665e-03, -1.239532e-03, 5.583734e-04, -1.358752e-04, 1.63301e-05, -7.83015e-07),
    16: (-6.57503, 2.24703e-03, -1.206609e-03, 1.8164e-04, 2.135871e-05, -7.376708e-06, 6.635631e-07, -2.085795e-08),
    17: (6.8053, -8.628672e-03, -3.576929e-05, 1.526231e-04, -4.301937e-05, 6.181997e-06, -3.937451e-07, 8.562046e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 12, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12681273B2/embodiment-7")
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
