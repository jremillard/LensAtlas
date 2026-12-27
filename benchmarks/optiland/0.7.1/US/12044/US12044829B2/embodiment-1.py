"""US12044829B2/embodiment-1: wide-angle lens, 7 elements, 4.92 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.92 / 1.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (-14.597, 0.32, (1.65, 21.8)),  # 1
    (173.1293, 0.433, None),
    (INF, -0.412, None),  # 3: stop
    (2.0453, 0.642, (1.544, 56)),
    (3.8916, 0.38, None),  # 5
    (5.6391, 0.296, (1.587, 28.3)),
    (6.1291, 0.006, None),
    (INF, 0.189, None),
    (-57.3839, 0.809, (1.544, 56)),
    (-2.9976, 0.536, None),  # 10
    (-2.717, 0.33, (1.679, 18.4)),
    (-4.5255, 0.335, None),
    (6.8155, 0.872, (1.544, 56)),
    (-7.275, 0.512, None),
    (4.3861, 0.55, (1.544, 56)),  # 15
    (1.4233, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (-94.0633, 5.17078552e-02, -2.24228808e-02, 1.37832517e-02, -5.48254815e-03, 1.17230216e-03, -1.02928951e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (99.0, 3.58445102e-02, 1.50886207e-02, -1.40435171e-02, 7.93351946e-03, -2.49566226e-03, 3.32660515e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.410289, -4.3456271e-02, 7.44964037e-02, -8.19436866e-02, 6.65573359e-02, -3.21133525e-02, 8.0554712e-03, -6.84973778e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.85075017e-02, 1.2064373e-02, 1.29011146e-03, -6.61839846e-03, 6.07295096e-03, -1.93924017e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -4.87409435e-02, -3.05402607e-02, 7.59115451e-02, -1.37163863e-01, 1.24016674e-01, -5.52609218e-02, 8.81258967e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -4.36921517e-02, -1.92762623e-02, 2.65350723e-02, -4.66507926e-02, 4.20582293e-02, -1.68405625e-02, 2.47543802e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -2.81218502e-02, -2.0585978e-02, 2.75208915e-02, -4.29669854e-02, 2.96194176e-02, -7.43079677e-03, 4.66573626e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -4.2999943e-02, -3.50281196e-03, 1.32672202e-02, -1.98393561e-02, 1.37338832e-02, -4.80924151e-03, 7.00613054e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -1.05694459e-01, 1.12625622e-01, -1.03968834e-01, 8.78266688e-02, -4.74688539e-02, 1.48641958e-02, -2.46060747e-03, 1.64560683e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -8.28834579e-02, 7.45318567e-02, -7.07769907e-02, 6.02770154e-02, -3.16669931e-02, 9.87833961e-03, -1.78420277e-03, 1.70474042e-04, -6.54981638e-06, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 4.24469144e-02, -2.80660807e-02, -1.22608223e-02, 2.52168634e-02, -1.87442741e-02, 8.59489616e-03, -2.62467688e-03, 5.38438561e-04, -7.29716751e-05, 6.25318998e-06, -3.06718239e-07, 6.55884858e-09, 0.0),
    14: (0.0, 1.30245589e-01, -5.08807418e-02, 4.04873603e-03, 4.01397023e-03, -1.96300189e-03, 4.80432177e-04, -7.52311899e-05, 7.95501274e-06, -5.67485048e-07, 2.62124526e-08, -7.07497907e-10, 8.45717275e-12, 0.0),
    15: (0.0, -5.66867207e-02, -1.04926934e-02, 2.3017106e-02, -1.42758415e-02, 5.10735826e-03, -1.17464558e-03, 1.8252635e-04, -1.96210519e-05, 1.46384171e-06, -7.44630036e-08, 2.4643684e-09, -4.78327366e-11, 4.13081834e-13),
    16: (-3.40373, -6.3158244e-02, 2.17028729e-02, -4.64843183e-03, 3.83388784e-04, 6.54700612e-05, -2.39505433e-05, 3.42992755e-06, -2.88305269e-07, 1.51656986e-08, -4.91214521e-10, 8.96622113e-12, -7.05971458e-14, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12044829B2/embodiment-1")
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
