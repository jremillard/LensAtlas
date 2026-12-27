"""US9235032B1/embodiment-4: miniature camera lens, 6 elements, 4.1 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.1 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.802, 0.599, (1.544, 55.9)),
    (63.272, 0.079, None),
    (10.636, 0.26, (1.64, 23.3)),
    (2.835, 0.39, None),  # 5
    (42.116, 0.634, (1.53, 55.8)),
    (-5.81, 0.513, None),
    (-2.5, 0.493, (1.53, 55.8)),
    (-1.138, 0.05, None),
    (-795.102, 0.468, (1.64, 23.3)),  # 10
    (5.1, 0.373, None),
    (-65.272, 0.349, (1.53, 55.8)),
    (1.804, 0.451, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.152, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-3.33, 7.5295e-02, -2.4113e-02, 2.088e-02, -1.4488e-02, 6.1751e-03, -9.1015e-03, 0.0, 0.0),
    3: (3.0, -5.1554e-02, 1.2633e-01, -1.5546e-01, 4.8445e-02, 5.5942e-04, -4.8953e-03, 0.0, 0.0),
    4: (-10.0, -9.3982e-02, 2.7671e-01, -5.1866e-01, 7.4558e-01, -8.0721e-01, 4.9731e-01, -1.2e-01, 0.0),
    5: (-15.0, 2.3639e-02, 1.2516e-01, -1.8275e-01, 1.2566e-01, 2.3339e-02, -8.6177e-02, 4.12e-02, 0.0),
    6: (-2.651, -8.0014e-02, -1.7872e-02, -2.3902e-02, 2.7444e-02, -4.2157e-02, 1.2372e-02, 0.0, 0.0),
    7: (-4.4133, -8.4321e-02, -2.6297e-03, -2.2052e-02, 6.2031e-03, 1.6543e-03, -1.7542e-03, 0.0, 0.0),
    8: (1.4219, -3.9723e-02, 7.7409e-03, 2.959e-02, -6.9957e-03, -5.1424e-04, 4.8839e-05, 0.0, 0.0),
    9: (-0.7155, 1.2452e-01, -9.4675e-02, 8.6501e-02, -2.6996e-02, 2.5781e-03, 1.0965e-05, 0.0, 0.0),
    10: (-10.0, -1.4716e-02, -1.1982e-02, 5.533e-03, -2.4008e-03, 7.0378e-05, 5.0728e-05, 0.0, 0.0),
    11: (-100.0, -2.7489e-02, 1.2534e-04, 4.5764e-04, -2.3139e-04, 2.4342e-05, 1.0069e-06, 0.0, 0.0),
    12: (-10.0, -1.4935e-01, 8.9802e-02, -4.1648e-02, 1.3389e-02, -2.5547e-03, 2.5813e-04, -1.0941e-05, 0.0),
    13: (-7.8954, -8.5966e-02, 4.785e-02, -2.0437e-02, 6.0805e-03, -1.2202e-03, 1.5392e-04, -1.0816e-05, 3.165e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235032B1/embodiment-4")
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
