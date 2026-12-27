"""US9952410B2/embodiment-4: miniature camera lens, 6 elements, 1.24 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.24 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.413, 0.6, (1.544, 55.9)),  # 1
    (1.286, 1.922, None),
    (-2.24, 1.5, (1.639, 23.3)),
    (-2.608, 0.849, None),
    (2.859, 0.579, (1.544, 55.9)),  # 5
    (-2.104, -0.155, None),
    (INF, 0.716, None),  # 7: stop
    (-2.983, 0.556, (1.544, 55.9)),
    (-0.87, 0.045, None),
    (-1.107, 0.289, (1.66, 20.4)),  # 10
    (17.868, 0.042, None),
    (-17.259, 0.805, (1.544, 55.9)),
    (-2.645, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.44, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.45331, 2.9919e-03, -6.1321e-04, 4.2433e-05, -1.1064e-06, 0.0, 0.0),
    2: (-0.42807, -4.5597e-03, -8.2262e-03, 4.8312e-03, -2.1728e-03, 0.0, 0.0),
    3: (-0.2748, -3.6969e-02, 2.9598e-02, 3.8037e-03, -5.1683e-03, 8.9896e-04, 0.0),
    4: (-2.2372, 5.8007e-03, 2.3265e-02, 7.8159e-03, -8.5664e-03, 5.1265e-03, 0.0),
    5: (-10.109, 1.9953e-02, 4.3551e-02, -1.569e-01, 2.3395e-01, -1.766e-01, 0.0),
    6: (-11.342, -1.8338e-01, 2.0031e-01, -1.5988e-01, 2.2522e-02, -5.3636e-03, 0.0),
    8: (-1.7884, 9.6899e-03, 1.8496e-01, -1.8385e-01, -1.6563e-01, 1.0102e-01, 0.0),
    9: (-2.8543, 5.0871e-01, -1.296e+00, 1.8135e+00, -1.2768e+00, 3.1478e-01, 0.0),
    10: (-1.218, 4.5497e-01, -1.4942e+00, 2.448e+00, -1.7043e+00, 4.1829e-01, 0.0),
    11: (-33.112, 7.7111e-02, -1.6968e-01, 2.4522e-01, -1.273e-01, 2.0458e-02, 0.0),
    12: (-90.0, 4.6102e-01, -5.4704e-01, 4.3032e-01, -2.1227e-01, 6.0712e-02, -7.65e-03),
    13: (-10.047, 5.4581e-02, 3.4272e-02, 1.0845e-02, -5.416e-02, 3.4556e-02, -6.7148e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952410B2/embodiment-4")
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
