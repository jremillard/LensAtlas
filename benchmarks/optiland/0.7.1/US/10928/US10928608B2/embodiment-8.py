"""US10928608B2/embodiment-8: wide-angle lens, 6 elements, 3.62 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.62 / 2.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.011, 0.378, (1.566, 37.4)),  # 1
    (5.938, 0.176, None),
    (INF, 0.219, None),  # 3: stop
    (-7.271, 0.536, (1.544, 56)),
    (-1.819, -0.224, None),  # 5
    (INF, 0.234, None),
    (-194.856, 0.33, (1.66, 20.4)),
    (4.667, 0.339, None),
    (-11.452, 0.483, (1.566, 37.4)),
    (11.304, 0.395, None),  # 10
    (-6.233, 1.317, (1.544, 56)),
    (-0.96, 0.01, None),
    (2.096, 0.618, (1.614, 26)),
    (0.783, 1.2, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-4.0545, 6.5635e-03, -1.5489e-02, 5.2134e-03, -2.1049e-02, 1.4608e-02, -2.7694e-03, 0.0, 0.0, 0.0),
    2: (3.4591, -2.4688e-02, -2.1694e-02, -1.4675e-02, 1.4983e-02, 5.0297e-03, -4.4335e-03, 0.0, 0.0, 0.0),
    4: (-37.622, -5.4413e-02, -3.4439e-02, -1.8964e-03, -3.9072e-02, -4.2675e-03, -6.6445e-03, 0.0, 0.0, 0.0),
    5: (-0.053398, 1.8341e-02, -2.1652e-01, 3.7819e-01, -5.1264e-01, 3.6515e-01, -1.233e-01, 0.0, 0.0, 0.0),
    7: (90.0, -7.4061e-02, -9.3878e-02, 1.0204e-01, -5.7872e-02, -6.4368e-02, 9.0193e-02, -3.6037e-02, 0.0, 0.0),
    8: (-90.0, 2.5789e-03, -8.6234e-02, 9.3828e-02, -7.0732e-02, 3.5776e-02, -1.0525e-02, 1.306e-03, 0.0, 0.0),
    9: (-48.903, -1.1884e-01, 6.6762e-02, -6.6052e-02, 3.1625e-02, 2.3552e-03, -5.4238e-03, 1.0546e-03, 0.0, 0.0),
    10: (-9.5196, -1.1092e-01, 5.469e-02, -3.2301e-02, 4.1665e-03, 2.7753e-03, -1.3184e-03, 1.843e-04, 0.0, 0.0),
    11: (6.0995, -1.5246e-02, -6.0896e-03, 1.8179e-02, -9.9518e-03, -1.3077e-03, 2.9062e-03, -1.0197e-03, 1.51e-04, -8.4327e-06),
    12: (-3.8959, -1.3028e-01, 1.0185e-01, -7.8939e-02, 4.8082e-02, -2.025e-02, 5.5987e-03, -9.4467e-04, 8.7065e-05, -3.3462e-06),
    13: (-0.95766, -9.7037e-02, 4.0354e-02, -1.5266e-02, 4.0032e-03, -6.936e-04, 7.7578e-05, -5.3756e-06, 2.1e-07, -3.5435e-09),
    14: (-3.6408, -1.797e-02, 3.4599e-03, -8.216e-04, 1.5678e-04, -1.9729e-05, 1.5399e-06, -7.2014e-08, 1.854e-09, -2.0271e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10928608B2/embodiment-8")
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
