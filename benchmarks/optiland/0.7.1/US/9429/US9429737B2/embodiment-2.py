"""US9429737B2/embodiment-2: miniature camera lens, 6 elements, 3.63 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.63 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.218, 0.35, (1.544, 55.9)),  # 1
    (-45.872, 0.001, None),
    (INF, 0.039, None),  # 3: stop
    (3.094, 0.338, (1.544, 55.9)),
    (3.811, 0.224, None),  # 5
    (40.24, 0.401, (1.535, 56.3)),
    (-3.558, 0.249, None),
    (-0.889, 0.315, (1.64, 23.3)),
    (-2.516, 0.03, None),
    (1.241, 0.35, (1.535, 56.3)),  # 10
    (4.34, 0.433, None),
    (2.789, 0.972, (1.535, 56.3)),
    (1.694, 0.492, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.412, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.9048, -2.717e-02, 8.1015e-03, -5.0604e-02, 8.1431e-02, -4.7155e-02, 0.0, 0.0),
    2: (3.0, -2.1356e-01, 6.7931e-01, -1.3264e+00, 1.4246e+00, -6.6174e-01, 0.0, 0.0),
    4: (-16.948, -2.3502e-01, 6.7148e-01, -1.42e+00, 1.4345e+00, -7.6572e-01, 0.0, 0.0),
    5: (-9.4924, -2.4678e-01, -6.2486e-02, -1.254e-02, -2.3331e-01, 3.8733e-01, -1.6718e-01, 0.0),
    6: (-20.0, -1.6031e-01, -1.6835e-01, -7.5469e-02, 2.2431e-01, -1.9756e-01, 1.9635e-01, 0.0),
    7: (-9.4568, -1.4791e-01, -1.8961e-01, 6.1565e-02, 1.5856e-01, -2.0985e-01, 1.2466e-01, 0.0),
    8: (-4.5453, -3.8419e-01, 4.5647e-02, 5.6141e-01, -6.4731e-01, 4.7526e-01, -1.6091e-01, 0.0),
    9: (2.1732, -3.0509e-01, 2.9703e-01, 9.9835e-03, -9.9276e-02, 9.3339e-02, -2.5774e-02, 0.0),
    10: (-9.3751, 7.8826e-02, -1.9025e-01, 9.2275e-02, -3.0406e-02, -9.285e-04, 2.3757e-03, 0.0),
    11: (3.0, 1.7557e-01, -3.8131e-01, 3.0878e-01, -1.7157e-01, 6.0698e-02, -1.1501e-02, 8.6055e-04),
    12: (-20.0, -1.9002e-01, 3.5324e-02, 1.8523e-02, -1.0336e-02, 2.2036e-03, -2.3069e-04, 9.7129e-06),
    13: (-2.9719, -1.8222e-01, 9.7623e-02, -4.2574e-02, 1.2934e-02, -2.4524e-03, 2.5592e-04, -1.1161e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9429737B2/embodiment-2")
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
