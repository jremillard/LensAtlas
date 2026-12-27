"""US9952410B2/embodiment-7: wide-angle lens, 6 elements, 1.83 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.83 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (-56.519, 0.789, (1.515, 56.5)),  # 1
    (4.234, 3.273, None),
    (-3.058, 1.488, (1.652, 58.5)),
    (-3.711, 2.043, None),
    (INF, 0.05, None),  # 5: stop
    (4.276, 0.546, (1.544, 56)),
    (-4.604, 0.927, None),
    (20.674, 1.11, (1.515, 56.5)),
    (-1.629, 0.357, None),
    (-0.908, 0.796, (1.66, 20.4)),  # 10
    (-5.386, 0.057, None),
    (-6.041, 0.662, (1.544, 56)),
    (-1.213, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.012, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-83.839, 6.2873e-05, 2.2963e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.4087, -2.4658e-03, 1.1594e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.82419, 7.6847e-03, 1.2044e-04, -4.3115e-05, -6.9055e-06, 0.0, 0.0, 0.0),
    4: (-1.8988, 1.4284e-02, -1.7168e-03, 4.6363e-04, -7.7148e-05, 0.0, 0.0, 0.0),
    6: (2.8929, 4.325e-02, -1.189e-02, 3.7641e-02, -1.8894e-02, 4.8398e-03, 5.9713e-15, 0.0),
    7: (-8.5404, 4.9997e-02, 2.5404e-03, 1.0369e-02, 4.131e-03, 2.6725e-03, 4.9404e-15, 0.0),
    8: (20.0, 4.5214e-02, -2.5373e-02, 5.9285e-03, -1.5583e-03, 1.4995e-13, 0.0, 0.0),
    9: (-3.334, 3.5922e-02, -4.6531e-02, -2.6702e-03, 5.535e-03, -7.6672e-04, 6.6843e-16, 0.0),
    10: (-1.5093, 6.4838e-02, -4.9095e-02, 2.0687e-03, 2.8273e-03, 0.0, 0.0, 0.0),
    11: (-90.0, -5.3418e-02, 2.4354e-02, -7.714e-03, 1.0719e-03, -3.0278e-05, 0.0, 0.0),
    12: (4.5673, -3.9904e-03, 9.052e-03, -6.3793e-04, 6.6118e-05, -8.2616e-06, -5.3866e-08, 0.0),
    13: (-0.91671, 6.7383e-02, 2.2236e-02, -6.9588e-03, 1.0348e-03, -8.8587e-05, 2.9551e-06, 1.9465e-19),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952410B2/embodiment-7")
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
