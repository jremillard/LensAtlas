"""US10310223B2/embodiment-1: miniature camera lens, 6 elements, 8.84 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.84 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.77, None),  # 1: stop
    (3.386, 1.6, (1.544, 55.9)),
    (-15.206, 0.369, None),
    (-7.436, 0.691, (1.639, 23.3)),
    (-4.532, 0.116, None),  # 5
    (6.319, 0.77, (1.66, 20.4)),
    (1.72, 1.86, None),
    (-8.426, 0.778, (1.639, 23.3)),
    (-5.248, 0.351, None),
    (-28.389, 0.733, (1.544, 55.9)),  # 10
    (-3.739, 0.764, None),
    (-6.139, 0.42, (1.515, 56.5)),
    (9.687, 0.5, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.597, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0086138, 2.3021e-04, -5.2824e-05, 7.7831e-05, -1.998e-05, 1.6017e-06, 0.0, 0.0),
    3: (41.097, 2.8945e-03, 3.2183e-03, -1.3479e-03, 2.4749e-04, -1.5101e-05, 0.0, 0.0),
    4: (-59.947, -1.4134e-02, 1.8565e-02, -9.135e-03, 2.468e-03, -3.2979e-04, 1.6722e-05, 0.0),
    5: (-27.957, 2.4031e-02, -5.5954e-03, 2.697e-03, -1.209e-03, 3.8569e-04, -4.452e-05, 0.0),
    6: (-2.0074, 2.6499e-02, -2.2342e-02, 1.0755e-02, -3.2868e-03, 6.1492e-04, -5.1833e-05, 0.0),
    7: (-1.1345, -2.6953e-02, 1.2891e-02, -4.1413e-03, 9.5536e-04, -9.958e-05, 0.0, 0.0),
    8: (-7.6213, -1.1887e-02, 2.0663e-03, -1.9106e-04, 2.54e-05, -2.4212e-06, 0.0, 0.0),
    9: (-43.868, -5.9339e-02, 3.3881e-02, -1.6041e-02, 4.656e-03, -7.9052e-04, 7.1981e-05, -2.6867e-06),
    10: (-86.898, -3.941e-02, 2.7684e-02, -1.1345e-02, 2.2039e-03, -2.3623e-04, 1.3807e-05, -3.6334e-07),
    11: (0.78643, -1.1801e-02, 1.4268e-02, -2.5604e-03, -2.8577e-04, 1.4197e-04, -1.6492e-05, 6.5982e-07),
    12: (1.9169, -4.521e-02, 3.0565e-02, -7.1295e-03, 9.3689e-04, -7.1385e-05, 2.9405e-06, -4.9555e-08),
    13: (8.789, -5.6202e-02, 1.8784e-02, -3.4194e-03, 4.0686e-04, -3.4449e-05, 2.0294e-06, -6.0823e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-1")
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
