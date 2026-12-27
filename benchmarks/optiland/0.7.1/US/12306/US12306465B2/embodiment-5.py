"""US12306465B2/embodiment-5: miniature camera lens, 5 elements, 6.26 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.26 / 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.06, None),  # 1: stop
    (12.9112, 2.175, (1.544, 56)),
    (-11.2002, 0.656, None),
    (-3.2096, 1.817, (1.686, 18.4)),
    (-5.1504, 0.127, None),  # 5
    (4.9609, 2.9, (1.744, 44.8)),
    (-6.562, 0.286, None),
    (-3.717, 1.022, (1.66, 20.4)),
    (-5.0373, 0.67, None),
    (-2.5198, 0.516, (1.669, 19.5)),  # 10
    (-5.2843, 1.663, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.289, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (13.1234, -4.00108e-03, -4.68775e-04, 3.49105e-05, -4.59017e-06, -2.87173e-07, 0.0, 0.0),
    3: (7.26595, -2.03836e-03, -1.06095e-03, 7.87169e-05, -1.93471e-06, 1.29734e-08, 0.0, 0.0),
    4: (-3.0831, 2.11704e-03, -1.62125e-03, 1.38163e-04, -2.97094e-06, 1.36668e-08, 0.0, 0.0),
    5: (-1.79628, 3.00515e-04, -2.81056e-04, 2.36821e-05, -8.17131e-07, 6.41053e-09, 0.0, 0.0),
    6: (0.139896, -4.7281e-03, 1.75765e-04, -9.49749e-06, 2.10151e-07, 1.82409e-10, 0.0, 0.0),
    7: (-4.62433, -9.43991e-04, 9.30241e-05, -8.70601e-06, 4.92755e-07, -5.77288e-10, 0.0, 0.0),
    8: (-0.91872, 5.45639e-03, -1.13618e-04, -6.30125e-07, 6.04374e-07, -1.65731e-08, -2.55772e-10, 0.0),
    9: (0.996869, 2.80957e-03, 6.5488e-04, -1.23152e-05, -2.83712e-06, 3.49715e-07, -5.11216e-11, 0.0),
    10: (-6.84014, 5.32989e-03, -2.16758e-04, -1.19281e-05, 1.08356e-06, 8.59463e-08, -3.44143e-10, -1.69568e-10),
    11: (-50.0, 2.06724e-02, -2.30735e-03, 1.07369e-04, 8.83897e-06, -1.89531e-06, 9.66649e-08, -8.5045e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12306465B2/embodiment-5")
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
