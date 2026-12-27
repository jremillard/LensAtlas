"""US12541080B2/embodiment-8: telephoto lens, 4 elements, 19.34 mm, f/3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 19.34 / 3.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.674, None),  # 1: stop
    (4.6575, 2.2, (1.534, 56)),
    (-35.9002, 0.437, None),
    (-3.0743, 1.394, (1.669, 19.5)),
    (-17.929, 0.041, None),  # 5
    (3.1643, 0.853, (1.669, 19.5)),
    (9.4178, 0.104, None),
    (INF, 0.567, None),
    (-5.2822, 1.03, (1.614, 25.6)),
    (-19.3425, 6.411, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.848, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.480938, 3.1359896e-04, -1.7892383e-04, -3.3565624e-06, 3.7690834e-06, -8.4326086e-07, 4.1913643e-08, 0.0),
    3: (69.7476, 1.6750973e-02, -6.9771525e-03, 1.5323703e-03, -2.1360528e-04, 2.4991094e-05, -3.5676402e-06, 2.6537595e-07),
    4: (-11.9706, 1.6314266e-02, -8.6343986e-03, 2.8935999e-03, -6.2744936e-04, 9.2827509e-05, -9.4058545e-06, 4.7317003e-07),
    5: (49.6496, 1.2625311e-02, -6.8483613e-03, 2.0243088e-03, -2.5398632e-04, 2.3629282e-06, 1.5655723e-06, -3.360668e-08),
    6: (-5.76419, -1.4047248e-02, 5.867901e-03, -2.3816928e-03, 4.9323604e-04, 1.2169729e-05, -1.8147011e-05, 1.8190152e-06),
    7: (-12.6903, -1.9831947e-02, 1.0146324e-02, -4.6081093e-03, 1.1353431e-03, -8.3120376e-05, -1.3318446e-05, 1.9857787e-06),
    9: (-29.6435, -3.012321e-02, 1.2397627e-02, -6.1215903e-03, 2.0808928e-03, -4.5456215e-04, 5.6035522e-05, -3.0306617e-06),
    10: (-99.0, -5.0239549e-04, -2.0900636e-04, 8.7039594e-05, -3.9314591e-05, 8.6484035e-06, -9.1418944e-07, 3.6388728e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541080B2/embodiment-8")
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
