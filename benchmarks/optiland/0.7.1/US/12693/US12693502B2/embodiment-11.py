"""US12693502B2/embodiment-11: miniature camera lens, 8 elements, 5.37 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 5.37 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.8473, 0.8, (1.658, 50.9)),  # 1
    (4.6276, 2.573, None),
    (9.2134, 2.044, (1.755, 52.3)),
    (-22.5767, 1.161, None),
    (INF, -0.4, None),  # 5
    (3.9218, 0.704, (1.544, 56)),
    (4.9053, 0.597, None),
    (INF, 0.15, None),  # 8: stop
    (34.2256, 0.2, (1.587, 28.3)),
    (4.5351, 0.049, None),  # 10
    (4.3096, 1.328, (1.544, 56)),
    (-4.2498, 0.755, None),
    (-10.7628, 0.849, (1.66, 20.4)),
    (4.0871, 0.03, None),
    (2.9981, 1.001, (1.639, 23.5)),  # 15
    (61.503, 0.934, None),
    (4.8109, 0.712, (1.587, 28.3)),
    (2.1808, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.494, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    6: (0.0, -6.1123504e-03, -9.9418325e-04, 3.4141614e-05, 2.2200184e-05, 2.334405e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -9.8508715e-03, -2.2203546e-03, 5.6684958e-04, 2.6589735e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -4.3107805e-02, 4.7403367e-02, -6.9858554e-02, 7.0398034e-02, -4.9404592e-02, 2.3261463e-02, -6.6048898e-03, 8.4332307e-04, 0.0, 0.0, 0.0, 0.0),
    10: (3.57404, -8.8381364e-02, 1.0386692e-01, -1.1458637e-01, 8.4304394e-02, -3.9376334e-02, 1.1193631e-02, -1.7812701e-03, 1.229353e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-27.5407, -1.4358029e-02, 4.2019503e-02, -5.1977156e-02, 3.8751835e-02, -1.7802379e-02, 4.9563345e-03, -7.6632337e-04, 5.0462431e-05, 0.0, 0.0, 0.0, 0.0),
    12: (-1.0, -1.9858843e-02, 3.5054654e-03, -3.1296913e-03, 1.9875874e-03, -7.4345589e-04, 1.446018e-04, -1.0161087e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -2.9476755e-02, 3.9883881e-03, -2.2007585e-03, 1.721014e-03, -8.5837098e-04, 2.3203885e-04, -3.1889632e-05, 1.7416848e-06, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -8.9812717e-02, 3.7940253e-02, -1.9996551e-02, 8.3724683e-03, -2.3652922e-03, 4.2685152e-04, -4.6951419e-05, 2.8729537e-06, -7.512669e-08, 0.0, 0.0, 0.0),
    15: (0.0, -7.3357962e-02, 4.2272162e-02, -2.8259217e-02, 1.4129815e-02, -5.2428739e-03, 1.4192841e-03, -2.7517454e-04, 3.6803356e-05, -3.1898555e-06, 1.601862e-07, -3.5283675e-09, 0.0),
    16: (0.0, 2.534067e-03, 1.0977636e-02, -7.6011018e-03, 2.6885307e-03, -6.1674544e-04, 9.6562259e-05, -1.0390815e-05, 7.555416e-07, -3.5447095e-08, 9.6813868e-10, -1.1689558e-11, 0.0),
    17: (0.0, -8.0146452e-02, 2.5149477e-02, -7.3480568e-03, 1.6340435e-03, -2.3160527e-04, 1.8504237e-05, -4.4453225e-07, -6.3659106e-08, 7.4645266e-09, -3.6988345e-10, 9.3245542e-12, -9.7596655e-14),
    18: (-1.0, -8.8044019e-02, 3.0803331e-02, -9.387779e-03, 2.182233e-03, -3.7506085e-04, 4.7149326e-05, -4.2941102e-06, 2.7873784e-07, -1.2518721e-08, 3.6846711e-10, -6.3775396e-12, 4.9104169e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693502B2/embodiment-11")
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
