"""US9435985B2/embodiment-8: wide-angle lens, 5 elements, 2.45 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.45 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.397, 0.305, (1.55, 56)),  # 1
    (5.138, 0.458, None),
    (INF, 0.066, None),  # 3: stop
    (8.22, 0.486, (1.55, 56)),
    (-2.925, 0.26, None),  # 5
    (-2.653, 0.25, (1.66, 20.4)),
    (8.925, 0.05, None),
    (-87.593, 1.11, (1.55, 56)),
    (-0.823, 0.079, None),
    (1.474, 0.495, (1.55, 56)),  # 10
    (0.63, 0.75, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.374, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.5618, 9.5453e-02, -4.4304e-02, 1.3315e-02, 2.5906e-02, -5.2394e-03, -1.7463e-02, 0.0),
    2: (-90.0, 2.6335e-01, -4.6505e-01, 7.4553e-01, -6.3844e-01, 1.3396e-01, 3.2945e-02, 0.0),
    4: (-89.972, -1.2857e-01, -3.2195e-02, -1.823e+00, 3.2605e+00, -6.5509e+00, 0.0, 0.0),
    5: (10.214, -3.3123e-01, 3.6409e-01, -2.459e+00, 4.7804e+00, -4.662e+00, 0.0, 0.0),
    6: (-6.5947, -6.457e-01, 1.8845e-01, 6.7187e-02, 2.312e-01, -3.7818e-02, 0.0, 0.0),
    7: (20.233, -3.6602e-01, 6.4707e-02, 3.3468e-01, -3.2778e-01, 9.0373e-02, 0.0, 0.0),
    8: (-90.0, 2.5011e-02, -4.382e-01, 9.2061e-01, -1.051e+00, 7.2308e-01, -2.9619e-01, 5.5842e-02),
    9: (-2.0618, -8.2117e-02, 5.159e-02, -3.3866e-02, 3.0042e-03, 1.7469e-02, -5.5871e-03, 0.0),
    10: (-12.583, -3.1621e-02, -5.0208e-02, 3.7204e-02, -1.2328e-02, 2.3143e-03, -2.3281e-04, 9.5769e-06),
    11: (-3.336, -8.2711e-02, 2.9035e-02, -7.7032e-03, 1.2562e-03, -1.2497e-04, 7.5543e-06, -2.2855e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435985B2/embodiment-8")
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
