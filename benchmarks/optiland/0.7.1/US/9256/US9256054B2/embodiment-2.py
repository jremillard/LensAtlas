"""US9256054B2/embodiment-2: miniature camera lens, 6 elements, 2.9 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.9 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.432, 0.35, (1.535, 55.7)),  # 1
    (1.837, 0.04, None),
    (1.831, 0.262, (1.544, 55.9)),
    (-63.211, 0.01, None),
    (INF, 0.04, None),  # 5: stop
    (3.253, 0.24, (1.639, 23.5)),
    (1.6, 0.172, None),
    (3.756, 0.297, (1.544, 55.9)),
    (53.214, 0.336, None),
    (-3.253, 0.272, (1.64, 23.3)),  # 10
    (-3.645, 0.06, None),
    (1.472, 0.55, (1.535, 55.7)),
    (1.013, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.365, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.71401, -1.0544e-01, 6.8936e-02, -5.927e-01, 1.1552e+00, -5.885e-01, -9.0848e-02, 0.0),
    2: (-3.6638, -2.6709e-01, -2.0489e-01, 1.1635e+00, 5.5052e-01, -1.1539e+00, -1.061e+00, 0.0),
    3: (-1.0462, -1.0947e-01, -3.4312e-02, 4.1311e-01, 8.6387e-01, 9.1481e-01, -5.1813e+00, 0.0),
    4: (20.0, -2.7722e-02, 5.1444e-01, -3.3604e+00, 4.1145e+00, 6.9217e+00, -1.4299e+01, 0.0),
    6: (2.7895, -3.0874e-01, 7.9566e-01, -1.935e+00, -4.0312e+00, 2.8716e+01, -3.4413e+01, 0.0),
    7: (-13.567, 7.9743e-02, 7.8692e-02, -2.0136e+00, 1.0172e+01, -2.3327e+01, 2.2195e+01, 0.0),
    8: (14.203, -1.1935e-01, -3.3032e-01, 2.4263e+00, -7.0765e+00, 1.5016e+00, 2.2485e+01, -2.9628e+01),
    9: (20.0, 1.0198e-02, -5.6977e-01, 2.3399e+00, -5.0747e+00, 5.7132e+00, -2.775e+00, 0.0),
    10: (-6.1596, 5.0489e-01, -2.3597e+00, 7.5032e+00, -2.1311e+01, 3.8084e+01, -3.6923e+01, 1.4388e+01),
    11: (-5.8119, -2.6703e-01, 1.6984e+00, -5.4967e+00, 8.9809e+00, -8.1312e+00, 3.7938e+00, -6.9575e-01),
    12: (-32.411, -4.8673e-01, 3.1848e-01, -6.9345e-02, -2.0985e-03, 2.9911e-03, -2.5923e-04, 0.0),
    13: (-6.9585, -2.1665e-01, 1.2255e-01, -4.5888e-02, 6.3163e-03, 2.4616e-04, -7.3938e-05, -3.0691e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9256054B2/embodiment-2")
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
