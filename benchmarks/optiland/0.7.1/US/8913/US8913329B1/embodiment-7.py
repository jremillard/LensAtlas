"""US8913329B1/embodiment-7: miniature camera lens, 5 elements, 2.91 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.91 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.326, 0.45, (1.544, 55.9)),  # 1
    (22.263, 0.019, None),
    (INF, 0.129, None),  # 3: stop
    (-2.951, 0.153, (1.65, 21.4)),
    (-5.396, 0.194, None),  # 5
    (-51.35, 0.277, (1.65, 21.4)),
    (4.445, 0.256, None),
    (-4.078, 0.917, (1.543, 48.7)),
    (-0.971, 0.464, None),
    (1.705, 0.311, (1.583, 30.2)),  # 10
    (0.719, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.7642, 4.2788e-01, -5.2493e-01, 7.3819e-01, -5.4858e-01, -1.3081e-01, 1.5632e-01, 0.0),
    2: (-30.0, 3.7381e-02, -3.6764e-02, -4.8884e-01, 1.6328e+00, -2.4191e+00, 1.4373e+00, 0.0),
    4: (-18.699, 8.8493e-02, -1.9999e-01, 8.0874e-01, -1.8886e+00, 4.5714e+00, -3.2379e+00, 0.0),
    5: (20.0, 3.5244e-02, -1.9146e-01, 1.7054e+00, -5.7116e+00, 1.1718e+01, -8.2556e+00, 0.0),
    6: (20.0, -5.3533e-01, 1.4695e-01, -5.2692e-02, -2.1878e-01, 3.8155e-02, 0.0, 0.0),
    7: (-22.635, -2.411e-01, 7.7675e-02, 7.1874e-01, -1.8569e+00, 2.4129e+00, -1.8697e+00, 6.8272e-01),
    8: (-30.0, -7.9401e-02, -7.2761e-02, 2.3815e-01, 6.99e-03, -2.5622e-01, 1.2766e-01, 0.0),
    9: (-3.2549, -2.6525e-01, 2.6796e-01, -2.9255e-01, 1.9822e-01, -5.0224e-02, 3.2298e-03, 0.0),
    10: (-29.434, -2.4492e-01, 1.705e-01, -6.2876e-02, 1.3903e-02, -1.6849e-03, 8.4159e-05, 0.0),
    11: (-5.0173, -1.1456e-01, 5.4021e-02, -1.3648e-02, 1.0234e-03, 1.6175e-04, -2.363e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8913329B1/embodiment-7")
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
