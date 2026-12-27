"""US12429670B2/embodiment-3: wide-angle lens, 5 elements, 1 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 1.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.4431, 0.55, (1.536, 56.1)),  # 1
    (1.6426, 0.769, None),
    (9.0914, 0.55, (1.634, 20.4)),
    (6.2078, 0.913, None),
    (INF, -0.115, None),  # 5: stop
    (2.7331, 0.734, (1.616, 23.5)),
    (-1.4712, 0.081, None),
    (INF, -0.021, None),
    (4.7281, 0.473, (1.535, 56)),
    (7.8706, 0.59, None),  # 10
    (2.1649, 0.45, (1.634, 20.4)),
    (2.8211, 0.5, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.162, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.3593539e-02, -4.0517384e-02, 1.6444336e-02, -4.7296987e-03, 9.1729307e-04, -1.1247694e-04, 7.8112745e-06, -2.3370966e-07, 0.0),
    2: (-0.224124, -5.2674891e-02, 4.4839812e-02, -1.3656893e-01, 1.6298222e-01, -1.0407518e-01, 3.7141405e-02, -6.2741394e-03, 3.0459573e-04, 0.0),
    3: (0.134785, -1.4887011e-01, 1.5024695e-01, -3.4500481e-02, 1.0037386e-03, -1.1882071e-02, 9.6405471e-03, -2.4963043e-03, 0.0, 0.0),
    4: (0.052827, -1.631594e-02, 1.3588904e+00, -6.6727521e+00, 2.4693608e+01, -5.5622492e+01, 7.5720463e+01, -5.6002019e+01, 1.6873569e+01, 0.0),
    6: (5.71514, -2.9149103e-02, 2.5363593e-02, -4.3558977e-02, -4.3906125e-02, 5.2355767e-01, -8.7591359e-01, 4.4913588e-01, 0.0, 0.0),
    7: (0.319298, 8.9574316e-02, 2.6446136e-01, -7.296792e-01, 1.2323895e+00, -9.083283e-01, 1.0706813e-01, 1.6782099e-01, 0.0, 0.0),
    9: (-0.0291036, -1.0746384e-01, 8.1805327e-01, -2.7609898e+00, 7.1578846e+00, -1.2026588e+01, 1.243724e+01, -7.1870638e+00, 1.7757856e+00, 0.0),
    10: (-0.142218, -3.3081376e-01, 9.4991947e-01, -4.8622589e+00, 2.2868639e+01, -6.6916108e+01, 1.2097708e+02, -1.3121343e+02, 7.8214316e+01, -1.9643709e+01),
    11: (0.00288996, -4.3173241e-01, 2.296009e-01, -3.089824e+00, 1.3533372e+01, -3.5289065e+01, 5.5848332e+01, -5.1232142e+01, 2.4804689e+01, -4.8338835e+00),
    12: (0.00154026, -9.5750029e-02, -3.9396592e-01, 7.0300288e-01, -7.5529046e-01, 5.2421176e-01, -1.4247759e-01, -7.1187014e-02, 5.9144979e-02, -1.1236891e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12429670B2/embodiment-3")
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
