"""US9207435B2/embodiment-4: miniature camera lens, 5 elements, 2.33 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.33 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.135, 0.392, (1.565, 56.5)),
    (5.516, 0.057, None),
    (-10.835, 0.18, (1.65, 21.4)),
    (39.061, 0.218, None),  # 5
    (9.257, 0.211, (1.65, 21.4)),
    (13.582, 0.292, None),
    (-45.822, 0.326, (1.65, 21.4)),
    (12.67, 0.07, None),
    (1.026, 0.557, (1.565, 56)),  # 10
    (0.933, 0.3, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19052, -7.8312e-02, 3.8174e-01, -2.5697e+00, 5.6527e+00, -7.9286e+00, 2.3256e+00, 0.0),
    3: (-1.0, -2.397e-01, -1.2608e+00, 7.2832e+00, -2.3597e+01, 3.9222e+01, -2.4238e+01, 0.0),
    4: (4.05, -2.1685e-01, 1.5719e-01, 4.6612e+00, -1.9856e+01, 3.9226e+01, -2.6534e+01, 0.0),
    5: (-19.12, -6.8367e-02, 6.8334e-01, 8.9534e-03, -4.6163e-01, -6.475e+00, 9.4131e+00, 0.0),
    6: (-30.0, -4.9648e-01, -3.5596e-01, -1.9174e+00, 3.4978e+01, -1.6387e+02, 3.1777e+02, -2.2422e+02),
    7: (-29.043, -3.6946e-01, -1.0736e-01, -5.1828e+00, 3.2629e+01, -8.5187e+01, 1.0437e+02, -4.4753e+01),
    8: (-30.0, 8.0338e-01, -2.9468e+00, 5.132e+00, -6.5488e+00, 4.781e+00, -1.93e+00, 4.8529e-01),
    9: (-1.0, 3.349e-01, -7.8972e-01, 8.0126e-01, -6.4266e-01, 3.85e-01, -1.325e-01, 1.8445e-02),
    10: (-1.5605, -8.9129e-01, 9.6397e-01, -6.4921e-01, 2.849e-01, -7.7689e-02, 1.1893e-02, -7.7957e-04),
    11: (-3.4293, -3.8997e-01, 4.1235e-01, -3.4925e-01, 1.9235e-01, -6.2592e-02, 1.0797e-02, -7.5535e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207435B2/embodiment-4")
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
