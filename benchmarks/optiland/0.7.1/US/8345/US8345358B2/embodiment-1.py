"""US8345358B2/embodiment-1: miniature camera lens, 5 elements, 5.05 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.05 / 2.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.9582, 0.5, (1.544, 55.9)),  # 1
    (1.55056, 2.19, None),
    (4.8631, 1.417, (1.544, 55.9)),
    (90.9091, 0.15, None),
    (INF, -0.05, None),  # 5: stop
    (5.636, 2.999, (1.62, 60.3)),
    (-5.636, 0.187, None),
    (11.2167, 0.318, (1.634, 23.8)),
    (2.73118, 0.21, None),
    (9.1145, 0.711, (1.544, 55.9)),  # 10
    (-6.8188, 3.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 2.859, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.66212, -9.91825e-04, -1.06236e-03, 1.50007e-04, -7.33746e-06, 0.0, 0.0),
    2: (-0.985189, 1.93492e-02, -1.0588e-03, 1.93798e-04, -3.18585e-05, 0.0, 0.0),
    3: (0.0, 8.02061e-03, 1.70387e-03, -4.65386e-04, 1.01368e-04, 0.0, 0.0),
    4: (181.788, 4.70355e-03, 2.56067e-03, -8.41304e-04, 2.53861e-04, 0.0, 0.0),
    8: (-99.0, -3.57307e-02, 9.47609e-03, -9.33684e-04, -5.84118e-05, 1.10023e-05, -4.17134e-07),
    9: (-7.57922, -2.34316e-03, 1.71494e-03, 3.60013e-04, -1.10415e-04, 0.0, 0.0),
    10: (-1.0, 1.31669e-02, 3.62072e-04, -2.27327e-04, 1.3956e-05, 0.0, 0.0),
    11: (-65.7179, -1.04651e-02, 9.49392e-03, -1.86708e-03, 1.55424e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8345358B2/embodiment-1")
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
