"""US9581789B2/embodiment-10: miniature camera lens, 5 elements, 5.45 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.45 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.451, 0.862, (1.544, 55.9)),  # 1
    (-7.892, -0.016, None),
    (INF, 0.066, None),  # 3: stop
    (-11.463, 0.3, (1.639, 23.5)),
    (2.606, 0.403, None),  # 5
    (14.458, 0.455, (1.639, 23.5)),
    (-14.275, 0.0, None),
    (INF, 0.171, None),
    (-8.933, 0.35, (1.544, 55.9)),
    (15.979, 0.997, None),  # 10
    (-5.533, 0.4, (1.535, 55.7)),
    (5.79, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.487, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.105, 2.4272e-01, -2.5071e-01, 2.4592e-01, -1.9648e-01, 9.0929e-02, -2.8597e-02),
    2: (9.6382, -1.047e-01, 1.2093e-01, -3.7416e-02, -8.0927e-02, 5.3253e-02, -7.7552e-03),
    4: (74.988, -3.0103e-02, 1.5793e-01, 6.1529e-01, -2.5474e+00, 3.5335e+00, -1.7448e+00),
    5: (4.2624, 1.1592e-01, 6.2025e-02, 1.2814e+00, -5.0702e+00, 9.2247e+00, -6.2975e+00),
    6: (-9.6336, -9.3674e-02, 3.445e-01, -3.5136e-01, 7.4918e-01, -5.2668e-01, 0.0),
    7: (27.452, -4.0353e-01, 1.4771e+00, -3.5615e+00, 4.9269e+00, -2.4719e+00, 0.0),
    9: (-3.3305, -2.0991e-01, 1.1906e+00, -2.7711e+00, 1.7196e+00, 1.67e+00, -1.8097e+00),
    10: (-5.2779, 2.1711e-01, 1.7701e-01, -9.5283e-01, 1.1913e+00, -6.7123e-01, 1.4481e-01),
    11: (-89.331, -6.1319e-02, 8.6926e-02, -4.3518e-02, 9.6963e-03, -6.1726e-04, -4.9237e-05),
    12: (-75.487, -2.5083e-02, -8.4826e-03, 1.6544e-02, -8.764e-03, 1.9603e-03, -1.6121e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-10")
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
