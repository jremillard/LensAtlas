"""US9709773B2/embodiment-5: miniature camera lens, 6 elements, 1.497 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.497 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.21922, 0.991456, (1.54, 59.7)),  # 1
    (0.95543, 2.732271, None),
    (3.23928, 2.179992, (1.633, 23.4)),
    (3.50614, 0.319077, None),
    (INF, -0.15682, None),  # 5: stop
    (3.42402, 1.093467, (1.54, 59.7)),
    (-3.30227, 0.070932, None),
    (6.54595, 0.833608, (1.55, 56.5)),
    (-3.44009, 0.23632, None),
    (-3.04446, 0.2, (1.65, 21.4)),  # 10
    (11.73985, 0.162925, None),
    (3.68452, 2.179099, (1.565, 58)),
    (-3.78725, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.463183, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.103779, -4.43021e-04, 3.91576e-05, 4.14477e-07, -7.09596e-08, 1.55977e-09, -3.99158e-12),
    2: (-0.852106, -1.70104e-02, 1.01012e-03, -5.85294e-04, 1.21414e-04, 6.86472e-07, 2.90386e-08),
    3: (-7.160232, 2.25125e-02, -5.47536e-03, 1.03515e-03, -2.14245e-04, 8.86157e-08, 1.78805e-10),
    4: (-2.795677, 7.57331e-02, 1.50783e-03, -2.80812e-03, -2.25697e-03, -6.4823e-07, -6.10718e-12),
    6: (6.142008, 3.87899e-02, -1.20056e-02, -9.91243e-04, -4.61103e-03, 2.72411e-07, -5.85547e-12),
    7: (1.098548, -4.09103e-03, 9.57725e-03, 2.41386e-03, 2.05835e-03, -3.945e-10, -4.98841e-12),
    8: (-7.952001, -7.09448e-03, 2.05714e-03, 2.51533e-03, -1.1319e-03, -3.95958e-10, -5.64887e-12),
    9: (-30.879394, -7.41044e-02, -9.4172e-03, -2.82675e-03, 4.10373e-03, -3.94651e-10, -5.8118e-12),
    10: (-17.721214, -2.29038e-02, -6.30316e-02, 2.01491e-02, -2.92559e-03, -3.96674e-10, -6.88038e-12),
    11: (34.463941, -4.4733e-02, 1.51301e-02, -3.71802e-03, 2.67939e-05, 4.9325e-07, -5.05495e-12),
    12: (-28.003641, -4.71913e-02, 1.5633e-02, -7.51377e-03, 2.53934e-03, -5.2505e-04, -4.53305e-12),
    13: (-14.018085, 1.76657e-02, -5.99345e-03, 6.88652e-04, -3.69661e-05, -5.20805e-07, -4.3254e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9709773B2/embodiment-5")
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
