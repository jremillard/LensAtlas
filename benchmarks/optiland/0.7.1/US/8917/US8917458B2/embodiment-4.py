"""US8917458B2/embodiment-4: miniature camera lens, 5 elements, 3.27 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.27 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.31509, 0.418, (1.544, 55.9)),  # 1
    (18.2777, 0.063, None),
    (INF, 0.305, None),  # 3: stop
    (3.8822, 0.299, (1.65, 21.4)),
    (1.7287, 0.18, None),  # 5
    (2.28841, 0.24, (1.544, 55.9)),
    (1.93211, 0.1, None),
    (2.3337, 1.317, (1.53, 55.8)),
    (-0.96394, 0.269, None),
    (93.0891, 0.31, (1.544, 55.9)),  # 10
    (0.86002, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-18.4195, 1.76703e-01, -2.22132e-01, 2.29622e-01, -1.67242e-01, 3.40727e-02, -2.44761e-02),
    2: (-1.0, -4.8198e-02, 1.26292e-03, -5.98842e-02, 5.09115e-02, -8.40715e-02, 1.78437e-03),
    4: (-1.0, -2.66361e-01, -6.50718e-02, 2.60842e-01, -7.86569e-01, 8.26478e-01, -3.8975e-01),
    5: (-6.98405, -1.10667e-01, -1.12076e-01, 2.45926e-01, -4.8235e-01, 3.19298e-01, -7.00729e-02),
    6: (1.57036, -2.28317e-01, 6.67211e-03, 2.61237e-01, -4.71297e-01, 1.80655e-01, 2.69011e-02),
    7: (-10.1148, -1.57501e-01, -9.6409e-02, 1.07003e-01, -7.61993e-02, 4.13872e-02, -1.18053e-03),
    8: (-0.345473, -6.10272e-02, 3.974e-02, -2.11002e-01, 3.06526e-01, -1.70593e-01, 3.32587e-02),
    9: (-5.01924, -5.0695e-02, 1.52332e-01, -1.23497e-01, 6.67318e-02, -1.67279e-02, 1.03629e-03),
    10: (-20.0, -1.23976e-01, -3.99877e-02, 3.87206e-02, -7.44134e-03, -2.77191e-03, 9.52056e-04),
    11: (-4.9282, -1.20863e-01, 4.13124e-02, -1.18226e-02, 1.85861e-03, -2.11589e-04, 1.60461e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8917458B2/embodiment-4")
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
