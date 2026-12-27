"""US10317646B2/embodiment-12: wide-angle lens, 6 elements, 1.38 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.38 / 2.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.074, 0.242, (1.545, 56.1)),  # 1
    (0.98, 0.387, None),
    (INF, -0.2, None),
    (0.986, 0.415, (1.545, 56.1)),
    (1.837, 0.207, None),  # 5
    (INF, 0.02, None),  # 6: stop
    (-58.243, 0.416, (1.545, 56.1)),
    (-1.095, 0.31, None),
    (2.774, 0.89, (1.545, 56.1)),
    (-0.96, 0.146, None),  # 10
    (-0.392, 0.307, (1.671, 19.5)),
    (-0.845, 0.045, None),
    (0.751, 0.573, (1.544, 56)),
    (1.0, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.07, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-53.407, 1.719e-01, -8.9135e-02, 2.9759e-02, 7.7062e-03, -5.2819e-03, 8.8746e-05, 0.0),
    2: (-0.33661, -2.4223e-01, -2.5285e-01, 5.6222e+00, -2.0785e+01, 3.6419e+01, -2.4593e+01, 0.0),
    4: (-2.5109, 8.9935e-03, -5.2655e-01, 8.1653e+00, -3.3556e+01, 7.3483e+01, -6.7765e+01, 0.0),
    5: (0.47769, 7.0212e-01, -6.1251e-01, 3.0453e+01, -1.6357e+02, 5.0306e+02, 0.0, 0.0),
    7: (90.0, -2.1196e-02, 9.0829e-01, -7.5641e+00, 4.695e+01, -9.1351e+01, 0.0, 0.0),
    8: (-0.18586, -3.443e-01, -4.9504e-01, 3.1282e+00, -1.7878e+01, 3.0915e+01, 0.0, 0.0),
    9: (-0.81204, -2.0571e-01, 5.4543e-01, -2.0218e+00, 4.6414e+00, -6.673e+00, 3.7273e+00, 0.0),
    10: (-0.45938, -5.2909e-01, 3.2837e+00, -7.6957e+00, 9.4631e+00, -6.5629e+00, 2.1438e+00, 0.0),
    11: (-1.2847, 1.5934e+00, -3.5587e+00, 6.6211e+00, -1.0622e+01, 9.7173e+00, -3.4072e+00, 0.0),
    12: (-5.2066, 6.2672e-02, 5.0163e-01, -8.1444e-01, 4.2664e-01, 6.9747e-02, -1.3301e-01, 3.1694e-02),
    13: (-2.8364, -3.2145e-01, 2.5558e-01, -1.6229e-01, 4.0832e-02, 5.6959e-03, -3.9165e-03, 4.2285e-04),
    14: (-1.3471, -3.255e-01, 2.3054e-01, -1.2702e-01, 4.8187e-02, -1.2087e-02, 1.7249e-03, -1.0243e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10317646B2/embodiment-12")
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
