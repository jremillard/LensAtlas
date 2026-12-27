"""US11262545B2/embodiment-4: telephoto lens, 6 elements, 14.47 mm, f/3.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 14.47 / 3.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.8, None),  # 1
    (3.198, 2.028, (1.545, 56.1)),
    (37.828, 0.176, None),
    (9.806, 0.32, (1.614, 26)),
    (2.615, 0.153, None),  # 5
    (4.387, 0.81, (1.488, 70.4)),
    (-22.977, 0.412, None),
    (INF, 0.22, None),  # 8: stop
    (-22.421, 0.536, (1.544, 56)),
    (4.734, 0.73, None),  # 10
    (-7.66, 0.455, (1.669, 19.5)),
    (-4.319, 0.357, None),
    (-6.754, 0.3, (1.544, 56)),
    (-16.531, 0.64, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 5.308, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.52567, -1.24e-03, -3.3481e-04, 4.7922e-05, -1.2888e-05, 8.3598e-07, 0.0, 0.0),
    3: (10.0, 1.0793e-02, -3.0966e-03, 1.7667e-03, -5.4602e-04, 8.1906e-05, 0.0, 0.0),
    4: (25.909, -3.914e-02, 1.9375e-02, -7.8822e-03, 1.7124e-03, -1.878e-04, 0.0, 0.0),
    5: (1.0559, -6.1123e-02, 2.6902e-02, -1.3215e-02, 3.4101e-03, -5.3079e-04, 0.0, 0.0),
    9: (-1.0, -3.1299e-03, 1.0057e-02, -9.4849e-04, -1.4774e-03, 2.6554e-04, 0.0, 0.0),
    10: (8.9346, -5.2823e-03, -8.0661e-04, 5.3618e-03, -3.2795e-03, -1.5939e-04, 0.0, 0.0),
    11: (22.221, 2.8514e-02, -5.5474e-02, 4.2691e-02, -1.7836e-02, 2.9263e-03, 0.0, 0.0),
    12: (-1.0, 4.0343e-02, -7.7303e-02, 5.8791e-02, -2.4013e-02, 3.7842e-03, 0.0, 0.0),
    13: (9.823, -9.9439e-03, -7.4282e-02, 6.9102e-02, -3.0083e-02, 4.9153e-03, -3.6555e-04, 6.9239e-05),
    14: (-79.264, -4.4266e-02, -1.7973e-02, 1.7757e-02, -4.2558e-03, -2.1862e-03, 1.1773e-03, -1.5742e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262545B2/embodiment-4")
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
