"""US9606325B2/embodiment-10: miniature camera lens, 5 elements, 6.22 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.22 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.475, None),  # 1: stop
    (1.633, 0.983, (1.544, 55.9)),
    (-6.659, 0.044, None),
    (9.666, 0.286, (1.639, 23.5)),
    (1.929, 0.451, None),  # 5
    (-3.513, 0.25, (1.535, 55.7)),
    (-7.704, 1.093, None),
    (-7.775, 0.809, (1.639, 23.5)),
    (-3.809, 0.36, None),
    (21.387, 0.269, (1.544, 55.9)),  # 10
    (3.27, 0.848, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.353, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.36451, 6.6533e-03, 1.5087e-02, -2.5467e-02, 2.2322e-02, -7.1768e-03, 0.0),
    3: (13.624, 8.4167e-02, -1.6022e-01, 2.3255e-01, -1.5989e-01, 3.8259e-02, 0.0),
    4: (-78.915, 3.3365e-02, -1.5817e-01, 3.1837e-01, -2.3566e-01, 5.1882e-02, 0.0),
    5: (-2.5411, 1.2273e-02, 9.5687e-02, -1.9993e-01, 5.5769e-01, -3.5707e-01, 0.0),
    6: (3.3942, 9.995e-02, -6.8569e-03, 2.3802e-02, 2.3318e-01, -1.8477e-01, 0.0),
    7: (27.878, 1.0303e-01, 1.3117e-02, -9.4318e-04, 1.3485e-01, -9.396e-02, 0.0),
    8: (27.164, -1.1456e-02, -2.7287e-02, 1.2633e-02, 1.2417e-03, 2.931e-04, 0.0),
    9: (-5.4928, -6.122e-04, -4.7179e-02, 3.1034e-02, -9.9029e-03, 1.5065e-03, 0.0),
    10: (89.842, -1.354e-01, 2.5257e-02, 1.4448e-02, -8.313e-03, 1.2088e-03, 6.616e-05),
    11: (0.12293, -1.8138e-01, 7.815e-02, -2.453e-02, 5.2421e-03, -8.1447e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606325B2/embodiment-10")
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
