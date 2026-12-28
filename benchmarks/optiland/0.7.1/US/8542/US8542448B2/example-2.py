"""US8542448B2/example-2: miniature camera lens, 5 elements, 7.85 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.85 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (4.4802, 0.8835, (1.68986, 53.2)),
    (-51.3955, 0.301, None),
    (-11.2764, 0.65, (1.63171, 23.3)),
    (10.0488, 0.4861, None),  # 5
    (5.2185, 0.712, (1.68986, 53.2)),
    (6.7507, 1.2994, None),
    (-13.6435, 1.2573, (1.53112, 55.4)),
    (-2.2896, 0.254, None),
    (19.0661, 1.0444, (1.50956, 56.5)),  # 10
    (2.0718, 1.321, None),
    (INF, 0.3, (1.51825, 64.1)),
    (INF, 1.1417, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (2.274473, -1.0867445e-04, -7.0700871e-03, -4.7702336e-03, 9.9876891e-03, -1.0254961e-02, 2.1777731e-03, 1.7363575e-03, -8.8820602e-04),
    3: (18.792893, 1.4887894e-03, -1.3024541e-02, 7.9055386e-03, -3.8083515e-03, 3.463813e-03, -2.4193687e-03, -9.2310846e-04, 5.7618397e-04),
    4: (16.446809, 5.197321e-03, -6.5011235e-03, 1.5825051e-02, -3.3658667e-03, 7.1511388e-03, -7.2564098e-03, -3.2206785e-04, 1.0061244e-03),
    5: (8.7729286, 2.0584444e-03, -2.1526942e-02, 2.0316471e-02, 2.7536033e-03, -1.5315624e-03, -2.4387401e-03, 3.0158479e-04, 1.8892967e-04),
    6: (-13.84473, -6.4839751e-03, -1.6502792e-02, -1.0751912e-04, 2.7735051e-03, 2.8254564e-03, -2.4153767e-03, 9.5719885e-04, -1.9923798e-04),
    7: (-27.175779, -4.0561762e-03, -1.0789741e-02, -2.4097992e-04, 1.1293396e-04, 6.1600782e-04, -8.3544753e-05, 1.4808904e-04, -4.318623e-05),
    8: (14.299905, 1.1685255e-03, -1.7438475e-03, 5.8203725e-03, -2.0761412e-03, -9.3910685e-04, 2.9758505e-04, 5.2252684e-05, -2.2892374e-05),
    9: (-4.5983808, -8.4636881e-03, 1.3787508e-03, 1.2422599e-03, 6.5833052e-04, -6.5627483e-04, 1.0716329e-04, -5.4582236e-06, 1.8550019e-06),
    10: (-15.174418, -1.3842331e-02, -1.2824758e-02, 2.2140203e-03, -9.7724127e-05, 1.0097307e-04, 1.9623729e-05, -1.0211352e-05, 7.2024209e-07),
    11: (-5.4788536, -5.9362225e-03, -1.7007892e-02, 5.0884361e-03, 5.4825985e-04, -5.8918611e-04, 1.1156463e-04, -6.1031809e-06, -1.883594e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8542448B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
