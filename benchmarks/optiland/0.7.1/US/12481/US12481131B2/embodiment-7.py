"""US12481131B2/embodiment-7: wide-angle lens, 9 elements, 4.18 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.18 / 1.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (-26.59, 1.25, (1.545, 56.1)),  # 1
    (4.38, 3.032, None),
    (10.45, 1.865, (1.74, 28.3)),
    (-71.51, 2.537, None),
    (-5.76, 1.762, (1.959, 17.5)),  # 5
    (-7.33, -0.435, None),
    (INF, 0.808, None),  # 7: stop
    (9.44, 3.254, (1.697, 56.2)),
    (-4.96, 0.005, (1.55, 43.9)),
    (-4.96, 0.6, (1.717, 29.5)),  # 10
    (17.76, 0.1, None),
    (6.73, 2.729, (1.804, 46.6)),
    (-66.96, 1.058, None),
    (14.87, 1.295, (1.923, 20.9)),
    (-20.03, 0.05, None),  # 15
    (-51.4, 0.7, (1.959, 17.5)),
    (9.0, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.895, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.6579893e-05, 4.8079623e-06, -2.2987559e-07, 5.2893637e-09, -4.4306421e-11, -4.7035593e-14, 3.5754942e-17),
    2: (-0.335083, -1.2340104e-04, -4.2933174e-05, 5.4856457e-06, -5.0683818e-07, 2.0231971e-08, -3.3725928e-10, 0.0),
    14: (-42.0659, -6.6919615e-04, -1.3629537e-04, -1.0333931e-05, 2.6182418e-06, -9.6254149e-08, 0.0, 0.0),
    15: (26.8896, 6.5145916e-04, -8.1504644e-05, 1.112628e-05, 3.0293996e-07, 1.452533e-08, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10, 7: 12, 8: 14, 9: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12481131B2/embodiment-7")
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
