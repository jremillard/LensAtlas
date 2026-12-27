"""US8605368B2/embodiment-4: miniature camera lens, 5 elements, 2.19 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.19 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.902328, 0.33, (1.544, 55.9)),  # 1
    (-5.3414, -0.01, None),
    (INF, 0.051, None),  # 3: stop
    (-2.482729, 0.178, (1.64, 23.3)),
    (-43.059786, 0.21, None),  # 5
    (-2.285083, 0.194, (1.64, 23.3)),
    (-8.120171, 0.122, None),
    (-2.091947, 0.455, (1.535, 56.3)),
    (-0.481529, 0.198, None),
    (-1.367431, 0.21, (1.535, 56.3)),  # 10
    (0.849174, 0.3, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.89765, 8.28802e-01, -2.06925e+00, 8.53854e-01, -5.93975e+00, -2.47996e+01, 1.58054e+01),
    2: (-4.24732, -2.37337e-01, -4.46253e-01, -2.52058e+00, 6.59751e+00, -2.74755e+01, 3.4765e+01),
    4: (-41.7253, 2.05446e-01, 1.45391e+00, -3.46751e+00, -4.84995e+00, 9.14297e+01, -6.60375e+01),
    5: (-50.0, 5.67085e-01, 5.8569e-02, 1.03857e+00, -1.03225e+01, 3.08164e+01, 8.76484e+00),
    6: (-1.0, -1.12544e+00, -1.00576e+00, 5.09222e+00, -1.07257e+01, 3.24352e+00, -1.77957e+01),
    7: (-1.0, -6.65942e-01, -4.5746e-01, 2.40547e+00, -7.90028e-01, 7.56914e+00, -9.32111e-01),
    8: (3.68932, 3.08723e-02, 4.76861e-01, -3.52602e+00, 1.0296e+01, -1.12056e+01, 1.93348e+00),
    9: (-3.02326, -4.52865e-01, 1.40491e+00, -1.80218e+00, 2.06271e+00, -1.44895e+00, -4.50982e-02),
    10: (-23.8892, -1.35613e-01, -1.00585e-01, 1.99674e-01, -3.43951e-02, -2.61751e-02, 3.86614e-03),
    11: (-11.4655, -2.24319e-01, 1.6469e-01, -1.16211e-01, 4.85854e-02, -1.27042e-02, 1.87772e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605368B2/embodiment-4")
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
