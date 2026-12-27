"""US9366847B2/embodiment-7: miniature camera lens, 7 elements, 4.73 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.73 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.714, 0.453, (1.57, 57)),  # 1
    (53.896, 0.001, None),
    (INF, 0.092, None),  # 3: stop
    (3.48, 0.24, (1.67, 20)),
    (2.518, 0.32, None),  # 5
    (-46.634, 0.552, (1.57, 57)),
    (-2.902, 0.05, None),
    (3.908, 0.24, (1.67, 20)),
    (2.419, 0.584, None),
    (-2.563, 0.3, (1.67, 20)),  # 10
    (-2.235, 0.276, None),
    (-7.575, 0.82, (1.57, 57)),
    (-88.329, 0.05, None),
    (2.6, 0.81, (1.57, 57)),
    (1.597, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.26177, -2.5356e-02, -1.9213e-02, 7.6342e-03, -1.7463e-02, 1.133e-02, -2.8194e-03, 0.0),
    2: (-6.525, -5.7176e-02, 4.5632e-02, -4.7487e-02, 2.0988e-02, -3.101e-03, -7.7148e-04, 0.0),
    4: (1.8576, -7.1846e-02, 7.5251e-02, -4.2279e-02, 1.5502e-02, -2.7759e-03, -9.6871e-04, 0.0),
    5: (-0.16501, -4.5661e-02, 3.275e-02, -1.4867e-02, 8.2797e-03, -3.8785e-03, 1.1016e-04, 0.0),
    6: (-50.0, 1.6108e-02, -1.7588e-02, 1.6199e-02, -9.0024e-03, 7.0617e-03, -2.3275e-03, 0.0),
    7: (-21.206, -6.0409e-02, 2.161e-02, -6.967e-03, -2.8227e-03, 2.3977e-03, -9.5273e-04, 0.0),
    8: (3.0, -1.0368e-01, -2.6568e-03, 4.9067e-03, 1.5674e-04, -3.4866e-03, 6.2578e-04, 0.0),
    9: (-13.362, -1.3129e-02, -2.7323e-02, 1.6072e-02, -3.9654e-03, -8.826e-04, 3.1609e-04, 0.0),
    10: (0.27888, 9.7307e-02, -8.9401e-02, 8.8811e-02, -5.9419e-02, 1.8121e-02, -1.6988e-03, -2.6189e-04),
    11: (-4.3508, 1.1018e-01, -2.1346e-01, 2.2001e-01, -1.4556e-01, 5.9059e-02, -1.4344e-02, 1.6581e-03),
    12: (-13.24, 1.8781e-01, -3.1018e-01, 2.7789e-01, -1.7179e-01, 6.758e-02, -1.5523e-02, 1.5532e-03),
    13: (3.0, 4.1508e-02, -5.6846e-02, 2.8227e-02, -8.4691e-03, 1.4798e-03, -1.3453e-04, 4.8827e-06),
    14: (-16.524, -1.0099e-01, 1.9853e-02, -5.982e-04, -2.0738e-04, 2.3117e-05, -6.2287e-07, -1.0998e-08),
    15: (-6.5146, -5.645e-02, 1.7962e-02, -4.3557e-03, 7.0226e-04, -6.973e-05, 3.7963e-06, -8.6093e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366847B2/embodiment-7")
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
