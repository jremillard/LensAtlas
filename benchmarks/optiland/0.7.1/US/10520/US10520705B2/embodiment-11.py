"""US10520705B2/embodiment-11: miniature camera lens, 6 elements, 4.71 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.71 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.478, None),  # 1: stop
    (1.839, 1.004, (1.545, 56.1)),
    (-35.472, 0.027, None),
    (-41.646, 0.271, (1.639, 23.5)),
    (4.486, 0.246, None),  # 5
    (INF, 0.156, None),
    (14.636, 0.302, (1.614, 26)),
    (7.439, 0.141, None),
    (53.229, 0.29, (1.614, 26)),
    (-142.888, 0.456, None),  # 10
    (3.945, 0.791, (1.544, 56)),
    (-31.488, 0.542, None),
    (10.195, 0.422, (1.534, 55.9)),
    (1.748, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.345, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.5672, 4.0548e-03, 1.0975e-02, -1.3102e-02, 5.9578e-03, -1.4884e-03, -4.3933e-04, 0.0, 0.0, 0.0),
    3: (0.0, -6.4204e-02, 1.4896e-01, -1.6346e-01, 7.8695e-02, -1.5164e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-35.249, -5.2934e-02, 2.1698e-01, -2.4459e-01, 1.4154e-01, -3.2958e-02, 1.5209e-03, 0.0, 0.0, 0.0),
    5: (1.5839, -1.4876e-03, 1.0175e-01, -1.3289e-01, 1.3448e-01, -7.983e-02, 2.6795e-02, 0.0, 0.0, 0.0),
    7: (89.755, -1.3209e-01, 1.5192e-01, -3.5811e-01, 4.2367e-01, -2.8656e-01, 8.213e-02, 0.0, 0.0, 0.0),
    8: (7.0665, -1.6191e-01, 1.3457e-01, -1.4354e-01, 7.2746e-02, -3.059e-02, 9.1602e-03, 0.0, 0.0, 0.0),
    9: (-84.326, -1.8305e-01, 7.7896e-02, 1.1546e-01, -1.85e-01, 9.8628e-02, -1.9535e-02, 0.0, 0.0, 0.0),
    10: (-0.52622, -1.6717e-01, 9.3023e-02, -1.9846e-02, 1.9769e-02, -1.7275e-02, 5.5711e-03, -6.1707e-04, 0.0, 0.0),
    11: (-0.56505, -5.2754e-02, -3.6336e-03, 1.6055e-02, -1.2165e-02, 4.2961e-03, -8.0033e-04, 7.9762e-05, -3.8281e-06, 5.946e-08),
    12: (-67.292, 1.4432e-02, -2.9206e-02, 2.5081e-02, -1.2267e-02, 3.5599e-03, -6.3406e-04, 6.7865e-05, -3.9931e-06, 9.9164e-08),
    13: (-38.19, -2.1536e-01, 9.2696e-02, -2.0495e-02, 3.1264e-03, -4.5503e-04, 6.387e-05, -6.3355e-06, 3.4978e-07, -7.9934e-09),
    14: (-7.4351, -1.0535e-01, 4.1714e-02, -1.0883e-02, 1.8367e-03, -2.0166e-04, 1.4476e-05, -6.8751e-07, 2.1496e-08, -3.5802e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520705B2/embodiment-11")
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
