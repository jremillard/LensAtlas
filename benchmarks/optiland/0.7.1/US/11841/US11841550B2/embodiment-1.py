"""US11841550B2/embodiment-1: miniature camera lens, 6 elements, 4.24 mm, f/2.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 2.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.165, None),  # 1: stop
    (-2.199, 0.422, (1.669, 19.5)),
    (-2.605, 0.05, None),
    (-9.923, 0.649, (1.544, 56)),
    (-2.128, 0.08, None),  # 5
    (INF, 3.0, (1.517, 64.2)),
    (INF, 0.05, None),
    (124.212, 0.244, (1.669, 19.5)),
    (3.78, 0.374, None),
    (-67.135, 0.9, (1.544, 56)),  # 10
    (-2.112, 0.1, None),
    (10.101, 0.717, (1.544, 56)),
    (15.756, 0.152, None),
    (INF, 0.1, None),
    (1.411, 0.427, (1.544, 56)),  # 15
    (0.947, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.143, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.7875, 1.363e-02, -4.2755e-02, 5.8431e-02, -3.1987e-02, -4.8458e-04, 1.0551e-02, 0.0),
    3: (-2.5155, 1.323e-02, 1.1695e-02, -3.455e-02, 1.9113e-02, 4.8271e-03, 8.331e-03, 0.0),
    4: (-27.353, -4.3632e-02, -3.9973e-02, 1.5447e-02, -1.4536e-02, -1.23e-02, 1.6333e-02, 0.0),
    5: (1.7548, -1.1037e-02, 1.4505e-02, -1.321e-02, 1.6267e-03, 2.4045e-03, -3.3472e-04, 0.0),
    8: (-20.868, 1.0411e-02, 3.141e-03, -6.5062e-06, -1.3839e-04, -1.664e-05, 5.5775e-06, 0.0),
    9: (0.21162, 9.7257e-04, 1.8995e-03, 2.6684e-04, -5.5576e-06, -2.0597e-05, -4.5191e-06, 0.0),
    10: (50.0, 1.173e-02, 6.374e-04, 4.7003e-04, 1.446e-04, 9.0381e-06, -9.6575e-06, 0.0),
    11: (-2.0444, 9.7136e-03, 2.2403e-03, -3.1361e-05, 4.0269e-05, 1.3392e-05, 6.3801e-06, 0.0),
    12: (6.5371, 1.4746e-02, -9.1109e-04, -1.2335e-04, -1.9364e-05, 3.5043e-08, 1.3424e-06, 0.0),
    13: (43.364, 1.724e-04, -3.0224e-03, 3.6607e-05, -8.5538e-06, -1.2851e-06, 2.3409e-06, 0.0),
    15: (-4.117, -1.2635e-02, -1.178e-02, 1.7069e-04, 3.3851e-04, 2.0124e-05, -6.0183e-06, 1.4608e-09),
    16: (-2.728, 2.2467e-03, -1.9446e-02, 5.5095e-03, -5.646e-04, -1.1856e-05, 4.6583e-06, -1.4873e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 12, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11841550B2/embodiment-1")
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
