"""US9366845B2/embodiment-5: miniature camera lens, 7 elements, 5.59 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.59 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.614, None),  # 1: stop
    (2.383, 0.857, (1.544, 55.9)),
    (19.86, 0.303, None),
    (-100.0, 0.48, (1.64, 23.3)),
    (3.513, 0.209, None),  # 5
    (3.401, 0.594, (1.544, 55.9)),
    (7.549, 0.209, None),
    (5.743, 0.315, (1.544, 55.9)),
    (50.057, 0.304, None),
    (-3.201, 0.28, (1.64, 23.3)),  # 10
    (-3.607, 0.407, None),
    (2.967, 0.506, (1.544, 55.9)),
    (2.969, 0.492, None),
    (3.615, 0.642, (1.544, 55.9)),
    (2.018, 0.45, None),  # 15
    (INF, 0.405, (1.517, 64.2)),
    (INF, 0.26, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10811, -2.606e-03, -2.0373e-03, 5.7872e-03, -4.6207e-03, 1.6981e-03, -2.3915e-04, 0.0),
    3: (90.0, -4.6221e-02, 7.0826e-02, -5.884e-02, 2.6393e-02, -5.8208e-03, 4.5226e-04, 0.0),
    4: (-90.0, -7.127e-02, 8.9664e-02, -6.4034e-02, 2.6293e-02, -5.5105e-03, 4.0694e-04, 0.0),
    5: (-61.5, 3.4637e-02, -4.9408e-02, 6.0255e-02, -3.808e-02, 1.2117e-02, -1.4506e-03, 0.0),
    6: (-25.137, 1.9711e-03, -5.2045e-03, 3.2705e-03, -3.3926e-03, 8.8285e-04, -1.6356e-06, 0.0),
    7: (-90.0, -6.2548e-03, -3.7399e-03, -2.0208e-03, -5.2849e-04, 1.3417e-04, 0.0, 0.0),
    8: (-77.232, -1.2959e-02, -9.0488e-03, -2.8225e-03, 1.4955e-04, 2.2501e-04, 0.0, 0.0),
    9: (-90.0, -4.9457e-02, 2.5771e-02, -1.3183e-02, -7.858e-03, 1.1335e-02, -4.1569e-03, 4.9563e-04),
    10: (0.85901, -2.7576e-02, 5.605e-02, -5.1619e-02, 2.6848e-02, -6.3375e-03, 4.7641e-04, 0.0),
    11: (-9.6217, -7.2823e-02, 5.7698e-02, -3.7112e-02, 1.4648e-02, -2.9591e-03, 2.406e-04, 0.0),
    12: (-22.824, -9.6573e-03, 5.5718e-03, -9.7778e-03, 3.4291e-03, -6.798e-04, 5.8337e-05, 0.0),
    13: (-26.785, -3.9287e-03, 2.2761e-03, -3.2864e-03, 7.5579e-04, -6.3018e-05, 1.6418e-06, 0.0),
    14: (-0.76801, -1.5339e-01, 4.2266e-02, -7.146e-03, 9.0915e-04, -8.3652e-05, 4.672e-06, -1.1473e-07),
    15: (-1.549, -1.129e-01, 3.6935e-02, -9.2042e-03, 1.5279e-03, -1.5392e-04, 8.3904e-06, -1.8806e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366845B2/embodiment-5")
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
