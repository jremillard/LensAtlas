"""US9671591B2/embodiment-6: miniature camera lens, 7 elements, 4.77 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.77 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.607, 0.456, (1.544, 55.9)),  # 1
    (9.345, 0.0, None),
    (INF, 0.05, None),  # 3: stop
    (6.831, 0.3, (1.639, 23.5)),
    (3.871, 0.229, None),  # 5
    (2.637, 0.3, (1.544, 55.9)),
    (2.842, 0.339, None),
    (-74.312, 0.666, (1.544, 55.9)),
    (-2.768, 0.084, None),
    (23.953, 0.3, (1.608, 25.7)),  # 10
    (3.962, 0.488, None),
    (-20.599, 0.855, (1.544, 55.9)),
    (-1.732, 0.365, None),
    (-17.811, 0.628, (1.53, 55.8)),
    (1.485, 0.6, None),  # 15
    (INF, 0.175, (1.519, 64.2)),
    (INF, 0.471, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.55297, -7.6032e-03, 7.4994e-03, -1.0763e-02, -5.9447e-03, 1.1968e-02, -5.5323e-03),
    2: (-10.144, -9.6166e-02, 7.4991e-02, -2.949e-02, -1.6013e-02, 2.1483e-02, -8.0878e-03),
    4: (0.0, -8.9886e-02, 8.7448e-02, -3.9773e-02, -2.4637e-03, 1.3457e-02, -5.4479e-03),
    5: (-1.0, -3.3265e-02, 3.4062e-02, -2.5969e-02, 1.1977e-02, -3.1647e-03, -3.6061e-06),
    6: (-8.2814, -1.9225e-02, -1.1578e-02, -1.0501e-02, 1.0671e-03, 0.0, 0.0),
    7: (-0.9428, -4.6633e-02, -2.4536e-03, -7.0138e-03, 5.4507e-04, 0.0, 0.0),
    8: (3.0, -1.8572e-02, 1.1814e-02, -2.4444e-02, 1.5649e-02, -4.3388e-03, 3.9678e-04),
    9: (-12.675, 2.4901e-02, -5.8431e-02, 1.2593e-02, 1.5606e-03, -3.3702e-04, -5.3848e-05),
    10: (-1.0, 8.0628e-02, -1.1321e-01, 6.6286e-02, -2.8482e-02, 8.0051e-03, -1.0142e-03),
    11: (-1.0, -1.4278e-03, -3.4217e-02, 2.0461e-02, -7.474e-03, 1.6525e-03, -1.5861e-04),
    12: (3.0, 5.7584e-02, -3.2215e-02, 2.7724e-04, 3.6952e-03, -1.2301e-03, 1.2432e-04),
    13: (-5.9448, 3.0406e-02, -5.0596e-03, -1.1199e-02, 5.4952e-03, -1.0511e-03, 7.6673e-05),
    14: (-1.1322, -1.846e-02, -2.2846e-02, 6.8102e-03, -4.4162e-04, -3.3555e-05, 3.6617e-06),
    15: (-5.8392, -2.9727e-02, 3.6302e-03, -2.4555e-04, -4.8613e-06, 1.3839e-06, -4.4656e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671591B2/embodiment-6")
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
