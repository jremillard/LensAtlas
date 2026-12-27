"""US11774728B2/embodiment-5: wide-angle lens, 7 elements, 3.84 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.84 / 1.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.2166, 0.341, (1.566, 37.4)),  # 1
    (-4.1888, 0.547, None),
    (INF, -0.32, None),  # 3: stop
    (2.2151, 0.373, (1.566, 37.4)),
    (2.9843, 0.366, None),  # 5
    (-27.6664, 0.22, (1.679, 18.4)),
    (-206.1856, 0.003, None),
    (INF, 0.027, None),
    (-180.8318, 0.7, (1.566, 61.1)),
    (-3.1629, 0.292, None),  # 10
    (15.8585, 0.264, (1.679, 18.4)),
    (8.0328, 0.636, None),
    (-3.8947, 0.737, (1.544, 56)),
    (-1.2821, 0.312, None),
    (3.4755, 0.57, (1.544, 56)),  # 15
    (1.0414, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (0.0, 1.38010507e-01, -6.80092561e-02, 3.45080416e-02, -1.31326653e-02, 3.49612213e-03, -5.49285429e-04, 3.41492887e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.957881, 2.40994001e-01, -2.15320777e-01, 2.09461148e-01, -1.54528656e-01, 7.62324711e-02, -2.14160058e-02, 2.48167153e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.1525, 1.04780763e-01, -2.17127858e-01, 3.17786815e-01, -3.17995563e-01, 1.92870137e-01, -5.00643393e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 2.42297742e-02, -3.0334445e-02, 1.13348552e-01, -1.11183741e-01, 6.54348258e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -3.19494798e-02, -8.79144122e-02, 9.23493023e-02, -1.27421438e-02, -4.70056439e-02, 3.02972102e-02, -3.43559106e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 1.02884362e-01, -3.70870885e-01, 4.28991067e-01, -2.11049924e-01, 2.24156434e-02, 8.23993374e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 1.50564776e-01, -3.63115509e-01, 4.02208652e-01, -2.09509402e-01, 3.31175703e-02, 4.30641164e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -6.17901012e-02, -1.90609751e-02, 7.50506166e-02, -1.42383746e-01, 1.3104791e-01, -5.98919469e-02, 1.06669848e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (86.1752, -1.47272824e-01, -6.45801451e-02, 1.27338606e-01, -1.50587729e-01, 9.060176e-02, -1.99322716e-02, 5.68914914e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-18.5121, -7.87880802e-02, -7.75507433e-02, 1.65416544e-01, -2.02837948e-01, 1.57812583e-01, -7.8014199e-02, 2.38382869e-02, -3.92959325e-03, 2.50160707e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 3.48854961e-02, -7.52068965e-02, 7.07918821e-02, -3.76607092e-02, 1.1548576e-02, -1.99563024e-03, 1.84056678e-04, -7.33347267e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-0.901682, 8.67985923e-02, -1.25394778e-01, 1.30444012e-01, -9.24864627e-02, 4.63109801e-02, -1.53550025e-02, 3.30770902e-03, -4.61990551e-04, 4.11578969e-05, -2.18534578e-06, 5.40681553e-08, 0.0, 0.0, 0.0),
    15: (0.0, -1.57144546e-01, -5.42592735e-02, 1.57646965e-01, -1.38584844e-01, 7.42037452e-02, -2.71511507e-02, 7.07460022e-03, -1.33439934e-03, 1.82691191e-04, -1.7983413e-05, 1.2410139e-06, -5.7031652e-08, 1.56891715e-09, -1.95634512e-11),
    16: (-1.00941, -3.44486225e-01, 2.1879247e-01, -1.13221366e-01, 4.51046791e-02, -1.36058572e-02, 3.08500556e-03, -5.23729187e-04, 6.62480486e-05, -6.18691352e-06, 4.19357623e-07, -2.00097351e-08, 6.36040183e-10, -1.20737768e-11, 1.03444175e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774728B2/embodiment-5")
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
