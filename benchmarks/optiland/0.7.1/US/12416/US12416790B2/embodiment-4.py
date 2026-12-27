"""US12416790B2/embodiment-4: miniature camera lens, 5 elements, 2.84 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.84 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.083, None),  # 1: stop
    (1.2293, 0.386, (1.545, 56.1)),
    (3.0666, 0.145, None),
    (5.2408, 0.19, (1.669, 19.5)),
    (2.9284, 0.081, None),  # 5
    (INF, 0.052, None),
    (44.7467, 0.267, (1.544, 56)),
    (-4.0326, 0.566, None),
    (3.8416, 0.368, (1.669, 19.5)),
    (1.8829, 0.089, None),  # 10
    (0.7023, 0.386, (1.534, 55.9)),
    (0.6714, 0.396, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.323, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.749453, 3.91891689e-02, -7.21507975e-02, 5.91685689e-01, -2.63605525e+00, 2.97898115e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-6.19874, -1.50713265e-01, -2.53510832e-01, -5.08270481e-01, 3.35835814e+00, -1.53647408e+01, 2.77857843e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (15.0627, -4.64440421e-01, 2.51887322e-01, -4.00959595e+00, 2.27282913e+01, -7.46300865e+01, 1.51685283e+02, -1.15192637e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-14.2518, -2.60467788e-01, 4.03466518e-01, -2.21594953e+00, 8.75613025e+00, -1.36816689e+01, 9.53678696e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (90.0, -2.07711124e-01, -2.30057846e-02, 3.30575113e+00, -1.80110105e+01, 4.94732445e+01, -6.41308923e+01, 2.96572782e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-21.4592, -1.23510018e-01, -1.42135806e+00, 1.04224275e+01, -3.79401704e+01, 8.30372716e+01, -1.03479344e+02, 6.75547852e+01, -1.81072366e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-54.2256, 4.16630796e-01, -1.97622682e+00, 5.8656711e+00, -1.33821386e+01, 2.0644743e+01, -2.08343198e+01, 1.33416083e+01, -5.16840058e+00, 1.09914009e+00, -9.82625858e-02, 0.0, 0.0, 0.0),
    10: (-39.7327, -4.88675871e-02, 7.11390451e-01, -2.68632323e+00, 4.69600613e+00, -5.12519566e+00, 3.78596081e+00, -1.92442823e+00, 6.60297582e-01, -1.45080728e-01, 1.83089613e-02, -1.00412833e-03, 0.0, 0.0),
    11: (-5.00684, -9.12563388e-01, 1.93459739e+00, -3.74418876e+00, 4.90316298e+00, -4.12836566e+00, 2.30831345e+00, -8.80740899e-01, 2.31338031e-01, -4.12851622e-02, 4.79267947e-03, -3.2695509e-04, 9.9569288e-06, 0.0),
    12: (-3.61987, -5.84622761e-01, 1.04185362e+00, -1.63139749e+00, 1.85594553e+00, -1.45917195e+00, 8.02938424e-01, -3.14182358e-01, 8.79020825e-02, -1.74506758e-02, 2.39855992e-03, -2.16802681e-04, 1.15784315e-05, -2.76469089e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12416790B2/embodiment-4")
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
