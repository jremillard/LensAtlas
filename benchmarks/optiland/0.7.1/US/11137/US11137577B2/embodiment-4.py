"""US11137577B2/embodiment-4: miniature camera lens, 6 elements, 5.47 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.47 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.479, None),  # 1: stop
    (1.466, 0.733, (1.545, 56.1)),
    (24.112, 0.194, None),
    (-18.649, 0.152, (1.639, 23.5)),
    (3.848, 0.34, None),  # 5
    (INF, 0.215, None),
    (-10.743, 0.244, (1.669, 19.4)),
    (-11.875, 0.991, None),
    (2.87, 0.491, (1.544, 56)),
    (1.648, 0.25, None),  # 10
    (106.789, 0.612, (1.614, 26)),
    (-200.0, 0.015, None),
    (6.538, 0.3, (1.65, 21.8)),
    (6.79, 0.6, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.114, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.24126, 1.3258e-02, -2.9121e-03, 2.5008e-02, -2.3198e-02, 1.2768e-02, 0.0, 0.0, 0.0),
    3: (56.022, -4.4611e-03, 6.4611e-02, -8.5595e-02, 8.5103e-02, -3.6183e-02, 0.0, 0.0, 0.0),
    4: (-99.0, -1.1545e-02, 2.4946e-01, -3.4494e-01, 2.8297e-01, -1.2639e-01, 0.0, 0.0, 0.0),
    5: (-30.914, 6.2698e-02, 2.7743e-01, -5.0372e-01, 7.9774e-01, -6.6246e-01, 2.2324e-01, 0.0, 0.0),
    7: (-36.678, -1.9236e-01, 1.8888e-01, -5.526e-02, 1.8117e-01, -1.7346e-01, 3.652e-02, 0.0, 0.0),
    8: (-79.353, -1.7528e-01, 2.048e-01, -1.0281e-01, 1.4574e-01, -7.2302e-02, 0.0, 0.0, 0.0),
    9: (-0.84337, -2.3419e-01, 8.4042e-02, -1.0231e-01, 1.0412e-01, -5.2007e-02, 1.2596e-02, -1.185e-03, 0.0),
    10: (-8.1926, -7.1472e-02, -3.6796e-02, 5.5512e-02, -2.8835e-02, 7.5313e-03, -9.369e-04, 2.8379e-05, 2.6135e-06),
    11: (-99.0, -7.9946e-02, 8.8904e-02, -4.0551e-02, 8.1368e-03, -3.2585e-04, -1.4252e-04, 2.332e-05, -1.1152e-06),
    12: (90.0, 1.4504e-02, -3.9888e-03, -1.8634e-03, 3.2944e-04, 4.4562e-05, -1.0922e-05, 5.0541e-07, 0.0),
    13: (-1.2346, 1.2288e-03, -2.3074e-03, 8.9291e-04, -1.5666e-04, 1.2315e-05, -3.7321e-07, 0.0, 0.0),
    14: (-6.0996, -7.4329e-02, 3.9729e-02, -8.9605e-03, 1.0542e-03, -6.4308e-05, 1.61e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137577B2/embodiment-4")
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
