"""US10444471B2/embodiment-12: miniature camera lens, 7 elements, 4.03 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.03 / 1.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.543, None),  # 1: stop
    (1.802, 0.778, (1.565, 30.2)),
    (5.33, 0.026, None),
    (3.724, 0.211, (1.643, 19.3)),
    (2.75, 0.216, None),  # 5
    (5.76, 0.285, (1.643, 19.3)),
    (8.023, 0.265, None),
    (55.498, 0.49, (1.565, 30.2)),
    (34.495, 0.253, None),
    (6.691, 0.256, (1.643, 19.3)),  # 10
    (8.918, 0.213, None),
    (4.937, 0.46, (1.643, 19.3)),
    (-4.133, 0.39, None),
    (-3.165, 0.227, (1.616, 23.5)),
    (2.617, 0.3, None),  # 15
    (INF, 0.3, (1.508, 64.2)),
    (INF, 0.281, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.37153, 2.0786e-03, 1.2547e-02, -1.9681e-02, 1.5743e-02, -6.4771e-03, 4.7303e-04, 0.0, 0.0, 0.0),
    3: (11.197, -1.2073e-01, 9.0657e-02, -3.8142e-02, -6.4085e-03, 1.0669e-02, -2.9733e-03, 0.0, 0.0, 0.0),
    4: (0.41482, -1.1958e-01, 6.1992e-02, 2.9713e-02, -5.5035e-02, 3.1801e-02, -5.579e-03, 0.0, 0.0, 0.0),
    5: (0.36442, -1.2722e-02, -7.7384e-02, 1.3358e-01, -1.2592e-01, 4.7586e-02, 0.0, 0.0, 0.0, 0.0),
    6: (-32.9, 1.0144e-02, -7.4602e-02, 4.7142e-02, -4.306e-02, -3.1865e-02, 8.2042e-02, -3.1227e-02, 0.0, 0.0),
    7: (-10.901, -2.141e-02, 4.7601e-03, -1.0353e-01, 2.3485e-01, -2.9485e-01, 2.1705e-01, -5.93e-02, 0.0, 0.0),
    8: (-99.0, -7.6493e-02, 2.2964e-02, -9.1881e-02, 9.7758e-02, -5.0742e-02, 1.2569e-02, 0.0, 0.0, 0.0),
    9: (90.0, -1.1174e-01, 8.6164e-02, -1.9607e-01, 1.7758e-01, -9.4195e-02, 3.1289e-02, -5.611e-03, 0.0, 0.0),
    10: (3.0086, -1.5859e-01, 1.5162e-01, -1.4574e-01, 8.3808e-02, -1.1894e-01, 8.9652e-02, -2.1607e-02, 0.0, 0.0),
    11: (-34.626, -1.2572e-01, -2.1019e-01, 6.1541e-01, -7.1763e-01, 4.0447e-01, -1.079e-01, 1.0837e-02, 0.0, 0.0),
    12: (-31.334, 1.4474e-01, -4.9976e-01, 4.0281e-01, 5.0031e-03, -3.1579e-01, 2.9644e-01, -1.3222e-01, 3.0107e-02, -2.8231e-03),
    13: (-4.6884, 3.5858e-01, -7.1477e-01, 6.7386e-01, -4.4227e-01, 2.0374e-01, -6.1095e-02, 1.1078e-02, -1.0926e-03, 4.4748e-05),
    14: (-0.97093, 1.5623e-02, -3.3173e-01, 3.0171e-01, -1.1988e-01, 2.5354e-02, -2.7809e-03, 1.0532e-04, 6.0632e-06, -4.995e-07),
    15: (-14.472, -1.1419e-01, -3.3134e-02, 8.142e-02, -4.8803e-02, 1.5854e-02, -3.1317e-03, 3.753e-04, -2.5026e-05, 7.0974e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10444471B2/embodiment-12")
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
