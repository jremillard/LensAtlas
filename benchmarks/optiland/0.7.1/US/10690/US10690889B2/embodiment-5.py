"""US10690889B2/embodiment-5: miniature camera lens, 5 elements, 5.075 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.075 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.227, None),  # 1: stop
    (1.481535184, 0.825, (1.5441, 56.0637)),
    (-5.590981562, 0.103, None),
    (-5.172370453, 0.364, (1.66099, 20.3809)),
    (8.511486662, 0.19, None),  # 5
    (67.48009847, 0.35, (1.5441, 56.0637)),
    (2.414208529, 0.173, None),
    (3.479444223, 0.382, (1.66099, 20.3809)),
    (9.647978379, 1.061, None),
    (-2.80016174, 0.35, (1.5441, 56.0635)),  # 10
    (11.96580347, 0.102, None),
    (INF, 0.15, (1.517, 64.13)),
    (INF, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.544099, 1.469074e-01, -1.75147e-01, 1.548421e-01, -1.700875e-01, -9.927132e-02, 2.13274e-01, -1.192011e-01),
    3: (-42.36044, -4.621228e-01, 1.06852e+00, -1.849906e+00, 1.929632e+00, -1.292212e+00, 5.287965e-01, -1.119778e-01),
    4: (12.736, -4.947922e-01, 2.064619e+00, -3.350968e+00, 2.619946e+00, -4.162402e-02, -1.181467e+00, 5.116125e-01),
    5: (-90.0, -3.624468e-01, 2.132287e+00, -3.470892e+00, 3.811505e+00, -4.879754e+00, 8.010917e+00, -5.434285e+00),
    6: (85.90403, -4.979071e-01, 2.096679e+00, -3.924688e+00, 4.558622e+00, -6.087872e+00, 8.918876e+00, -5.762584e+00),
    7: (-5.153701, -3.668933e-01, 1.536464e+00, -1.692115e+00, -2.007623e+00, 7.500066e+00, -7.666323e+00, 2.711369e+00),
    8: (9.659187, -3.239472e-01, 4.576625e-01, 4.475251e-01, -2.370532e+00, 3.15452e+00, -1.813514e+00, 3.322183e-01),
    9: (-68.19067, -7.502929e-02, -3.885037e-02, 8.460729e-01, -1.790492e+00, 1.901222e+00, -1.048485e+00, 2.329349e-01),
    10: (-34.29406, -3.533548e-01, 8.503679e-03, 3.904789e-01, -3.991238e-01, 1.92989e-01, -4.710941e-02, 4.645172e-03),
    11: (-83.56338, -2.177429e-01, 1.358018e-02, 1.108118e-01, -9.408032e-02, 3.802233e-02, -8.237371e-03, 7.701686e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690889B2/embodiment-5")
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
