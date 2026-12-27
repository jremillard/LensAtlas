"""US8385006B2/embodiment-3: miniature camera lens, 6 elements, 4.46 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.46 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.68524, 0.542, (1.544, 55.9)),  # 1
    (76.2903, 0.008, None),
    (INF, 0.075, None),  # 3: stop
    (3.4957, 0.25, (1.632, 23.4)),
    (1.76332, 0.199, None),  # 5
    (3.3875, 0.302, (1.544, 55.9)),
    (5.8605, 0.448, None),
    (-1.88146, 0.472, (1.632, 23.4)),
    (-2.59198, 0.141, None),
    (5.1938, 0.63, (1.544, 55.9)),  # 10
    (4.0111, 0.193, None),
    (1.58319, 0.536, (1.544, 55.9)),
    (1.57778, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.406, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.532817, -5.69598e-03, -2.46613e-02, 3.58648e-03, -3.85316e-02, 5.47527e-04, 0.0),
    2: (-1.0, -5.26592e-02, 2.74979e-03, -3.12279e-02, -1.31973e-02, 1.40366e-02, 0.0),
    4: (-10.0, -2.22636e-02, 9.05107e-02, -5.80411e-02, 1.6412e-02, 3.60695e-02, 0.0),
    5: (-2.81013, 3.73435e-02, 3.98767e-02, 1.10009e-01, -1.75759e-01, 1.43017e-01, 0.0),
    6: (-1.0, -1.2826e-02, -3.25173e-03, 9.28602e-03, 3.55072e-02, -1.63569e-05, 0.0),
    7: (-1.0, -6.41027e-03, -1.67201e-02, 2.22358e-03, 1.38083e-02, 1.07848e-02, 0.0),
    8: (-0.409418, -4.28663e-02, 1.78059e-02, -3.08921e-02, 3.57849e-02, -2.63837e-02, 0.0),
    9: (2.34374, -6.88771e-02, 7.75948e-02, -2.04321e-02, 8.85034e-03, -8.60488e-04, 0.0),
    10: (2.34521, -5.97523e-02, 1.52538e-03, 7.06467e-04, -8.21833e-04, -5.62729e-05, 0.0),
    11: (0.0, -4.1729e-02, -2.28651e-03, 5.45892e-04, 6.26931e-06, -3.3035e-05, 0.0),
    12: (-5.68341, -8.48349e-02, 6.46958e-03, 3.20023e-04, -3.00675e-05, 5.48489e-06, 0.0),
    13: (-5.03798, -7.29846e-02, 8.14468e-03, -1.41081e-03, 7.09856e-05, 2.07934e-05, -1.664e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8385006B2/embodiment-3")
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
