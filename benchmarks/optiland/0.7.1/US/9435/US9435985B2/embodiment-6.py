"""US9435985B2/embodiment-6: wide-angle lens, 5 elements, 2.61 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.61 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.081, 0.332, (1.639, 23.5)),  # 1
    (8.705, 0.609, None),
    (INF, 0.065, None),  # 3: stop
    (5.543, 0.55, (1.544, 55.9)),
    (-2.089, 0.32, None),  # 5
    (-2.171, 0.26, (1.65, 21.5)),
    (13.039, 0.05, None),
    (-101.024, 1.081, (1.544, 55.9)),
    (-0.739, 0.158, None),
    (-98.772, 0.695, (1.53, 55.8)),  # 10
    (0.878, 0.65, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (7.257, 1.2431e-01, -3.5588e-02, 1.378e-02, 2.557e-02, -2.5359e-02, 1.0396e-02, 0.0),
    2: (-90.0, 2.3467e-01, -2.1516e-01, 4.5707e-01, -5.8611e-01, 4.6365e-01, -1.185e-01, 0.0),
    4: (-90.0, -6.3209e-02, 5.2856e-02, -1.8814e+00, 3.0844e+00, -6.3419e+00, 0.0, 0.0),
    5: (5.7862, -2.4442e-01, 3.3241e-01, -2.2776e+00, 4.9253e+00, -4.4959e+00, 0.0, 0.0),
    6: (-3.0929, -6.5182e-01, 1.9611e-01, 6.9933e-02, 2.3126e-01, -3.6995e-02, 0.0, 0.0),
    7: (-35.573, -3.6566e-01, 6.4669e-02, 3.3821e-01, -3.2452e-01, 9.2791e-02, 0.0, 0.0),
    8: (-12.339, 2.5032e-03, -4.3572e-01, 9.2147e-01, -1.051e+00, 7.2281e-01, -2.9652e-01, 5.5596e-02),
    9: (-2.2896, -9.1902e-02, 5.1264e-02, -3.3548e-02, 3.1118e-03, 1.7492e-02, -5.5857e-03, 0.0),
    10: (70.62, -2.2455e-02, -4.9104e-02, 3.7257e-02, -1.2332e-02, 2.3112e-03, -2.3371e-04, 9.5769e-06),
    11: (-5.0181, -6.8021e-02, 2.5305e-02, -7.3557e-03, 1.2418e-03, -1.2552e-04, 7.5364e-06, -2.2448e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435985B2/embodiment-6")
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
