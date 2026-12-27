"""US10948695B2/embodiment-2: miniature camera lens, 7 elements, 4.05 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.05 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.39, None),  # 1: stop
    (2.208, 0.488, (1.545, 56)),
    (4.016, 0.03, None),
    (2.103, 0.23, (1.66, 20.4)),
    (1.512, 0.115, None),  # 5
    (2.355, 0.665, (1.544, 55.9)),
    (-47.07, 0.0, None),
    (INF, 0.33, None),
    (-9.651, 0.28, (1.66, 20.4)),
    (-10.856, 0.341, None),  # 10
    (-3.756, 0.451, (1.566, 37.4)),
    (-2.353, 0.053, None),
    (3.677, 0.589, (1.688, 18.7)),
    (2.682, 0.485, None),
    (5.177, 0.37, (1.544, 55.9)),  # 15
    (1.884, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.17456, -5.1106e-04, -9.4003e-03, 1.6369e-03, -2.1212e-03, 3.0256e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-34.621, 7.315e-02, -7.9343e-02, 4.6589e-02, -1.6629e-02, 1.9837e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-1.2104, -8.8802e-02, 4.9736e-02, -4.7243e-02, 3.8832e-02, -1.6662e-02, 2.5021e-03, 0.0, 0.0, 0.0),
    5: (-0.82875, -1.381e-01, 1.088e-01, -8.7711e-02, 4.2081e-02, -1.077e-02, 9.973e-04, 0.0, 0.0, 0.0),
    6: (-13.549, 8.8817e-02, -7.7278e-02, 8.453e-02, -7.9332e-02, 3.9663e-02, -7.4806e-03, 0.0, 0.0, 0.0),
    7: (-83.489, -3.036e-02, -3.8535e-03, 2.2067e-04, -5.8776e-05, -1.8758e-04, 1.0607e-04, 0.0, 0.0, 0.0),
    9: (-29.584, -1.203e-01, 2.8337e-02, -9.5762e-02, 1.3262e-01, -8.3328e-02, 2.3937e-02, -2.3326e-03, 0.0, 0.0),
    10: (-40.395, -9.4815e-02, 4.9041e-02, -1.313e-01, 1.4107e-01, -6.8158e-02, 1.0638e-02, 2.138e-03, -6.3511e-04, 0.0),
    11: (-41.515, -4.2891e-02, 3.8433e-01, -1.0995e+00, 1.697e+00, -1.6601e+00, 1.019e+00, -3.7678e-01, 7.5603e-02, -6.2369e-03),
    12: (-9.8656, 1.0382e-02, 6.8445e-02, -2.3876e-01, 3.2635e-01, -2.5975e-01, 1.199e-01, -3.0798e-02, 4.0405e-03, -2.0967e-04),
    13: (-46.095, 5.5167e-02, -1.8739e-01, 1.6406e-01, -9.5214e-02, 3.7093e-02, -1.199e-02, 3.1889e-03, -5.1298e-04, 3.3536e-05),
    14: (-7.7981, -3.1916e-02, -3.3584e-02, 3.2596e-02, -1.7009e-02, 5.3169e-03, -1.0078e-03, 1.1459e-04, -7.2536e-06, 1.9727e-07),
    15: (-90.0, -1.4162e-01, -2.0917e-02, 4.6379e-02, -1.8932e-02, 4.1463e-03, -5.5558e-04, 4.5577e-05, -2.0978e-06, 4.1274e-08),
    16: (-4.0532, -1.6126e-01, 7.1269e-02, -3.0054e-02, 1.0542e-02, -2.4818e-03, 3.6526e-04, -3.2245e-05, 1.5595e-06, -3.1694e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10948695B2/embodiment-2")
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
