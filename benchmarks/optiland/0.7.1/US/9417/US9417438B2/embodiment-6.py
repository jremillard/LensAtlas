"""US9417438B2/embodiment-6: wide-angle lens, 5 elements, 1.67 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.67 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.501, 0.305, (1.544, 55.9)),  # 1
    (4.247, 0.357, None),
    (INF, 0.049, None),  # 3: stop
    (12.889, 0.392, (1.544, 55.9)),
    (-2.334, 0.03, None),  # 5
    (2.544, 0.23, (1.639, 23.5)),
    (1.729, 0.126, None),
    (-3.891, 0.726, (1.544, 55.9)),
    (-0.566, 0.03, None),
    (0.908, 0.27, (1.639, 23.5)),  # 10
    (0.445, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.394, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-15.843, 4.7296e-01, -4.2834e-01, 6.7234e-01, -2.5631e-01, 1.4683e-02, 0.0, 0.0),
    2: (-2.3059, 9.6548e-01, -2.5542e+00, 9.7255e+00, -1.4882e+01, 6.465e+00, 0.0, 0.0),
    4: (-86.96, -1.1651e-01, -2.9956e+00, 3.5143e+01, -2.372e+02, 4.4466e+02, 0.0, 0.0),
    5: (9.2483, -1.0638e+00, 1.4648e+00, 3.4927e+00, -2.8962e+01, 2.6452e+01, 0.0, 0.0),
    6: (-0.87827, -1.0307e+00, -1.7642e+00, 2.4839e+01, -1.0007e+02, 1.9269e+02, -1.3945e+02, 0.0),
    7: (-2.8682, 2.3533e-01, -4.4161e+00, 1.9924e+01, -4.7259e+01, 5.7534e+01, -2.7595e+01, 0.0),
    8: (-8.497, 8.5182e-01, -3.0427e+00, 7.439e+00, -5.8261e+00, -1.1151e+01, 2.5711e+01, -1.4731e+01),
    9: (-1.7188, 6.3559e-01, -4.2743e+00, 1.5593e+01, -3.6957e+01, 5.4413e+01, -4.142e+01, 1.2216e+01),
    10: (-4.1271, -7.1649e-01, 7.6299e-01, -1.7875e+00, 3.4315e+00, -3.637e+00, 1.9571e+00, -4.1599e-01),
    11: (-3.6422, -4.6492e-01, 2.9013e-01, -3.1367e-02, -1.3503e-01, 1.2348e-01, -4.8558e-02, 7.4909e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9417438B2/embodiment-6")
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
