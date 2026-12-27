"""US9989739B2/table-24: camera lens, 7 elements, 3.454 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.454 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.67274538, 2.461, (1.801, 34.97)),  # 1
    (9.699015657, 6.857, None),
    (-24.7692235, 2.237, (1.565, 58)),
    (6.483797176, 2.446, None),
    (20.48291569, 15.825, (1.893, 20.4)),  # 5
    (-38.91762965, 1.169, None),
    (INF, -0.854, None),  # 7: stop
    (7.973023232, 2.525, (1.497, 81.61)),
    (-19.23273402, 2.342, None),
    (-11.26351416, 0.491, (2.003, 19.32)),  # 10
    (58.31178541, 0.407, None),
    (36.01747345, 3.923, (1.565, 58)),
    (-9.748388134, 0.05, None),
    (7.000754553, 6.159, (1.565, 58)),
    (15.63425933, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.671, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.332773, -1.349406e-06, 4.098697e-07, 3.9784e-09, -4.187095e-11),
    4: (-1.861082, 6.225339e-04, -4.10962e-07, 2.064657e-08, 3.240164e-09),
    12: (-20.0329, -1.286089e-04, -5.566681e-05, 1.427094e-06, -5.258126e-08),
    13: (-7.423809, -1.331489e-03, 3.511665e-06, 1.025195e-07, -1.188508e-08),
    14: (-0.724061, -3.598437e-04, 2.172751e-06, 1.033355e-07, -9.549427e-10),
    15: (2.965283, 7.250703e-04, -1.00539e-05, -5.84064e-07, 3.272168e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989739B2/table-24")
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
