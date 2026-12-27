"""US8335043B2/table-16: miniature camera lens, 6 elements, 7.02 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.02 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.04296, 1.0, (1.544, 55.9)),  # 1
    (1.383038, 0.835, None),
    (3.450955, 0.7, (1.583, 30.2)),
    (2.877969, 0.274, None),
    (INF, -0.061, None),  # 5: stop
    (12.188173, 1.232, (1.514, 56.8)),
    (-3.056951, 0.1, None),
    (5.116671, 1.701, (1.62, 60.3)),
    (-5.674184, 0.423, None),
    (-3.927837, 0.8, (1.634, 23.8)),  # 10
    (10.015949, 0.348, None),
    (1.342477, 0.647, (1.583, 30.2)),
    (0.744233, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),  # 15
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.318, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.602433, -1.63429e-02, -3.58702e-03, 3.60635e-04, -5.95707e-06, 0.0),
    2: (-1.33095, -2.07173e-02, -1.06907e-02, 2.75208e-03, -4.4731e-04, 0.0),
    3: (-2.83683, -4.67069e-02, -1.65708e-02, 2.15112e-03, 3.23418e-04, 0.0),
    4: (-2.12343, -1.8436e-02, -1.86081e-02, 7.63394e-03, -1.23139e-03, 0.0),
    6: (46.7689, 2.53178e-02, 2.06757e-03, -1.71021e-03, 2.66247e-04, 0.0),
    7: (-0.854369, 3.27662e-03, 4.006e-03, 5.5858e-04, 3.78255e-04, 5.20859e-07),
    10: (-2.02757, -1.5774e-03, 9.85428e-04, 1.88582e-05, -3.40924e-05, 0.0),
    11: (-7.40309, -2.01794e-03, -5.03407e-05, 3.88595e-05, -1.75675e-05, 4.21744e-06),
    12: (-100.159, -3.28179e-04, 1.05626e-03, -6.89113e-05, -2.00144e-05, 0.0),
    13: (-100.0, -2.51502e-02, 4.59625e-03, -3.32044e-05, -5.92695e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8335043B2/table-16")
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
