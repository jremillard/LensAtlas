"""US12761451B2/embodiment-9: wide-angle lens, 6 elements, 1.61 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.61 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.1576, 0.699, (1.511, 56.8)),  # 1
    (1.0418, 1.014, None),
    (INF, -0.29, None),
    (2.3306, 1.567, (1.656, 21.3)),
    (3.5559, 0.086, None),  # 5
    (INF, 0.055, None),  # 6: stop
    (3.7892, 0.836, (1.511, 56.8)),
    (-60.8066, 0.081, None),
    (INF, -0.006, None),
    (2.2256, 0.673, (1.544, 56)),  # 10
    (-1.6401, 0.287, None),
    (-0.6913, 0.336, (1.697, 16.3)),
    (-1.1193, 0.25, None),
    (1.214, 0.704, (1.544, 56)),
    (1.9653, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.25, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.111, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-2.94937, -6.6982836e-03, 2.7356893e-03, -3.072354e-04, 1.3575135e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-0.736958, -6.6241523e-02, 1.443037e-02, -2.2327143e-02, 2.0458253e-02, -4.9311365e-03, 0.0, 0.0, 0.0),
    4: (-7.06221, 4.858771e-02, -4.73718e-02, 3.4910792e-02, -1.2220603e-02, 1.2071597e-03, 0.0, 0.0, 0.0),
    5: (-28.9714, 2.2971219e-01, -9.2312048e-02, 8.5958255e-01, -3.0285153e+00, 4.2990593e+00, 0.0, 0.0, 0.0),
    7: (-29.5161, 2.0666771e-01, -3.1572901e-01, 2.270957e+00, -8.750454e+00, 1.6068066e+01, -1.129042e+01, 0.0, 0.0),
    8: (5.0, -4.8617416e-01, 6.9164982e-01, -2.6650384e-01, -6.6414521e-01, 8.2359743e-01, -2.4856575e-01, 0.0, 0.0),
    10: (-35.1644, -5.6667615e-02, -3.210878e-01, 1.2533096e+00, -1.7113803e+00, 1.0971248e+00, -2.7588784e-01, 0.0, 0.0),
    11: (-12.7956, -1.610411e-01, 3.286466e-01, -1.2675235e+00, 2.7007356e+00, -2.8205681e+00, 1.4073863e+00, -2.6383778e-01, 0.0),
    12: (-0.946825, 1.1135703e+00, -2.1572718e+00, 3.4774844e+00, -3.7922896e+00, 2.5665681e+00, -1.041686e+00, 1.9768916e-01, 0.0),
    13: (-0.729851, 4.7446961e-01, -7.0041536e-01, 1.1064176e+00, -1.1082789e+00, 6.3631084e-01, -2.0463436e-01, 3.4187331e-02, -2.3069006e-03),
    14: (-1.01355, -2.1727826e-01, 1.2359248e-01, -6.3791532e-02, 2.3915252e-02, -6.5088623e-03, 1.1899423e-03, -1.2435504e-04, 5.4769258e-06),
    15: (-2.60501, -3.5764808e-02, -2.3793051e-03, 7.6413823e-03, -4.5861364e-03, 1.4348961e-03, -2.5130345e-04, 2.2738519e-05, -8.1244967e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12761451B2/embodiment-9")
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
