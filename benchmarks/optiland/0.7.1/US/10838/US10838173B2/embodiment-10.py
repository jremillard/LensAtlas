"""US10838173B2/embodiment-10: miniature camera lens, 7 elements, 4.22 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.22 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.368, None),  # 1: stop
    (2.165, 0.576, (1.545, 56.1)),
    (13.268, 0.03, None),
    (2.272, 0.22, (1.669, 19.5)),
    (1.644, 0.396, None),  # 5
    (INF, 0.081, None),
    (6.213, 0.267, (1.544, 56)),
    (4.32, 0.13, None),
    (6.567, 0.764, (1.544, 56)),
    (-4.314, 0.174, None),  # 10
    (-1.305, 0.312, (1.639, 23.5)),
    (-1.937, 0.081, None),
    (1.408, 0.37, (1.544, 56)),
    (2.064, 0.713, None),
    (2.471, 0.401, (1.534, 55.9)),  # 15
    (1.369, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.61064, -2.0116e-03, -9.998e-03, 1.4088e-02, -2.2357e-02, 1.5232e-02, -4.6823e-03, 0.0, 0.0, 0.0),
    3: (-2.8921, -1.0951e-02, 9.3835e-03, -3.2594e-03, -9.6511e-03, 6.8785e-03, -2.1015e-03, 0.0, 0.0, 0.0),
    4: (-14.605, 6.185e-02, -1.0729e-01, 1.275e-01, -8.9549e-02, 3.2252e-02, -4.252e-03, 0.0, 0.0, 0.0),
    5: (-2.9877, -6.9717e-03, 7.3356e-03, 1.8499e-02, -1.3737e-02, 1.8709e-03, 9.2574e-04, 0.0, 0.0, 0.0),
    7: (14.665, -9.4709e-02, 2.7362e-02, -2.4125e-02, -4.1325e-02, 5.0437e-02, -1.4429e-02, 0.0, 0.0, 0.0),
    8: (-77.178, -3.0428e-02, -1.1908e-01, 1.8618e-01, -2.4472e-01, 1.5757e-01, -3.4025e-02, 0.0, 0.0, 0.0),
    9: (-23.915, -7.88e-02, 2.1346e-02, -1.4023e-03, -6.757e-02, 5.903e-02, -1.3057e-02, 0.0, 0.0, 0.0),
    10: (-1.0788, -1.2004e-01, 8.2517e-02, -2.435e-02, -7.8749e-03, 3.9395e-03, -1.0739e-04, 0.0, 0.0, 0.0),
    11: (-2.7448, -5.5938e-02, 5.2201e-02, 1.5551e-02, -3.5812e-02, 2.1606e-02, -5.7972e-03, 5.7193e-04, 0.0, 0.0),
    12: (-0.65616, -6.2812e-02, 1.2687e-01, -9.7343e-02, 4.7289e-02, -1.1424e-02, 1.1371e-03, -2.4812e-05, 0.0, 0.0),
    13: (-7.0651, 1.1447e-01, -1.6688e-01, 1.2305e-01, -7.6517e-02, 3.6029e-02, -1.1551e-02, 2.2864e-03, -2.4591e-04, 1.0852e-05),
    14: (-0.49568, 3.8574e-02, -9.2998e-02, 4.0431e-02, -7.3307e-03, -6.3853e-04, 6.1445e-04, -1.3044e-04, 1.2643e-05, -4.7979e-07),
    15: (-14.47, -2.0009e-01, 1.0974e-01, -5.6957e-02, 2.4551e-02, -6.8427e-03, 1.1667e-03, -1.1841e-04, 6.5927e-06, -1.5536e-07),
    16: (-5.7248, -1.2924e-01, 7.1205e-02, -3.4893e-02, 1.2707e-02, -3.1595e-03, 5.0973e-04, -5.0287e-05, 2.7374e-06, -6.2814e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10838173B2/embodiment-10")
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
