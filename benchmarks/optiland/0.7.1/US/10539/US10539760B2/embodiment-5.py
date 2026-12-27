"""US10539760B2/embodiment-5: wide-angle lens, 6 elements, 3.22 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.22 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.494, 0.7, (1.517, 64.2)),  # 1
    (2.388, 1.987, None),
    (-8.12, 0.895, (1.544, 56)),
    (7.73, 0.07, None),
    (7.39, 2.28, (1.804, 46.6)),  # 5
    (-6.841, -0.082, None),
    (INF, 0.546, None),  # 7: stop
    (2.697, 2.005, (1.544, 56)),
    (-3.222, -0.42, None),
    (INF, 0.47, None),  # 10
    (-2.765, 0.683, (1.639, 23.5)),
    (15.678, 1.451, None),
    (5.135, 1.406, (1.534, 55.9)),
    (13.901, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.2, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.971, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -2.8777e-02, 6.7547e-03, -1.5423e-03, 3.0923e-04, -2.8302e-05),
    4: (-0.89949, -2.8248e-02, 7.8365e-03, -1.7157e-03, 3.2556e-04, -2.9194e-05),
    8: (0.038565, -8.5587e-03, 1.1127e-03, -8.0457e-04, 1.8783e-04, -2.0668e-05),
    9: (-0.14721, -1.8534e-03, 1.2687e-02, -6.0044e-03, 1.3505e-03, -1.1908e-04),
    11: (0.011601, 3.694e-02, -1.6604e-03, -2.1578e-03, 7.5578e-04, -7.6495e-05),
    12: (15.296, 4.6345e-02, -1.1455e-02, 3.4656e-03, -7.2626e-04, 6.717e-05),
    13: (-0.062113, -3.0552e-03, -2.6439e-04, 1.1588e-04, -1.4812e-05, 5.7635e-07),
    14: (0.0, -5.9118e-03, -2.5844e-04, 7.7155e-05, -7.524e-06, 1.7297e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10539760B2/embodiment-5")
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
