"""US10175454B2/embodiment-6: miniature camera lens, 6 elements, 2.14 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.14 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.173, 2.51, (1.804, 46.5)),  # 1
    (3.728, 4.218, None),
    (-6.372, 3.8, (1.639, 23.5)),
    (-5.477, 2.712, None),
    (INF, -0.151, None),  # 5: stop
    (2.766, 1.8, (1.535, 55.7)),
    (-2.535, 0.08, None),
    (-7.902, 0.718, (1.639, 23.5)),
    (2.936, 0.387, None),
    (-7.388, 1.115, (1.535, 55.7)),  # 10
    (-1.747, 0.636, None),
    (-3.971, 0.55, (1.639, 23.5)),
    (16.198, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.612, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-2.5573, -2.4884e-03, 5.1867e-05, 1.7218e-06, -8.7788e-08, 0.0, 0.0),
    4: (-0.40093, 7.0752e-04, 1.8356e-05, -4.8022e-07, 0.0, 0.0, 0.0),
    6: (-0.68626, 1.4641e-03, 3.271e-03, -9.7552e-03, 7.4727e-03, -3.0934e-03, 0.0),
    7: (0.18609, -9.0324e-04, -2.7663e-02, 2.4701e-02, -1.2454e-02, 2.1397e-03, 0.0),
    8: (-89.112, -7.9042e-02, -1.7291e-02, 9.461e-03, 6.5752e-03, -7.3413e-03, 1.8922e-03),
    9: (-0.38239, -1.2888e-02, -3.9758e-03, 1.6479e-03, -7.2362e-05, 0.0, 0.0),
    10: (-90.0, 5.8161e-03, 4.671e-02, -2.7001e-02, 6.7683e-03, -6.8677e-04, 0.0),
    11: (-2.0708, 1.7969e-02, 2.4621e-03, 4.9743e-03, -1.5108e-03, 1.0696e-04, 0.0),
    12: (-14.566, 1.147e-02, -4.3964e-04, -3.7745e-04, 7.5023e-05, -4.1965e-06, 0.0),
    13: (-21.909, -9.401e-03, 1.6705e-03, -3.3511e-04, 3.5006e-05, -1.5869e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175454B2/embodiment-6")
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
