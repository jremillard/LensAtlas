"""US11774728B2/embodiment-8: wide-angle lens, 7 elements, 3.33 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.33 / 1.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.2236, 0.486, (1.545, 56.1)),  # 1
    (-3.2013, 0.729, None),
    (INF, -0.242, None),  # 3: stop
    (2.1063, 0.3, (1.562, 44.6)),
    (2.5943, 0.232, None),  # 5
    (4.2056, 0.22, (1.679, 18.4)),
    (4.177, 0.103, None),
    (INF, -0.056, None),
    (9.5478, 0.727, (1.544, 56)),
    (-3.8225, 0.145, None),  # 10
    (-22.9385, 0.25, (1.679, 18.4)),
    (21.0756, 0.513, None),
    (-2.975, 0.689, (1.544, 56)),
    (-1.0505, 0.222, None),
    (3.2532, 0.5, (1.544, 56)),  # 15
    (1.0036, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.216, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (0.0, 8.09760544e-02, -2.1501285e-02, 7.11478818e-03, -1.89131966e-03, 3.57442043e-04, -3.91604481e-05, 1.88207692e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (1.68687, 1.40103759e-01, -6.12097616e-02, 4.1647124e-02, -2.092428e-02, 7.20298586e-03, -1.41553637e-03, 1.2642972e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.23524, 7.10649157e-02, -7.50436243e-02, 6.05097757e-02, -2.10193867e-02, 3.92711699e-04, 1.68546123e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 6.41449286e-02, -4.14405502e-02, 1.00322188e-01, -7.49263346e-02, 4.94134996e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.49947216e-02, -4.80014025e-02, -3.85824871e-02, 1.59307916e-01, -2.58302484e-01, 2.12411228e-01, -7.33877785e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 5.91336766e-03, -6.12975791e-02, -3.87755623e-02, 5.72240987e-02, -6.44355469e-03, -8.32743331e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 4.49747242e-02, 7.36943499e-04, -1.08289143e-01, 1.36754708e-01, -5.08482977e-02, 2.36975177e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.41811398e-01, 1.68314776e-01, -3.15996212e-01, 3.39159252e-01, -1.83576086e-01, 3.95247761e-02, -1.09718134e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-51.7446, -2.96635107e-01, 3.0614384e-01, -6.12992299e-01, 6.79015118e-01, -4.4984553e-01, 1.72489215e-01, -2.69895775e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (60.5016, -1.58197934e-01, 1.26697391e-01, -9.03060403e-02, -7.14956167e-02, 2.09636647e-01, -1.94578846e-01, 9.22961162e-02, -2.16158343e-02, 1.95203515e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 7.96079291e-03, -5.8658617e-02, 9.90967683e-02, -6.41278832e-02, 1.88505482e-02, -2.17179457e-03, -2.11724934e-05, 1.49605457e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-0.983763, 1.9152706e-01, -3.7015709e-01, 4.90618639e-01, -4.55366805e-01, 3.02179428e-01, -1.35868799e-01, 4.04279955e-02, -7.83145626e-03, 9.50229705e-04, -6.56069307e-05, 1.96645335e-06, 0.0, 0.0, 0.0),
    15: (0.0, -3.53500321e-02, -2.38815707e-01, 3.24380057e-01, -2.34860671e-01, 1.09966305e-01, -3.55423286e-02, 8.18663139e-03, -1.3649308e-03, 1.65414307e-04, -1.44688136e-05, 8.93706871e-07, -3.71933559e-08, 9.42384656e-10, -1.10674105e-11),
    16: (-1.00196, -3.22139571e-01, 1.69683388e-01, -6.73652856e-02, 1.75060358e-02, -1.91836528e-03, -5.13524044e-04, 2.88937839e-04, -6.81562688e-05, 9.96066496e-06, -9.67265467e-07, 6.26221431e-08, -2.60121842e-09, 6.27465425e-11, -6.68293723e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774728B2/embodiment-8")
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
