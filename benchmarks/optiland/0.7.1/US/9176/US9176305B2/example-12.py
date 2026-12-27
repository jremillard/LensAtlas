"""US9176305B2/example-12: camera lens, 6 elements, 5.39 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.39 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.5007, 1.75, (1.58913, 61.1)),  # 1
    (3.5189, 1.25, None),
    (5.3751, 2.5, (1.83481, 42.7)),
    (-21.4699, 0.5791, None),
    (INF, 0.7, None),  # 5: stop
    (-2.2141, 0.8, (1.63355, 23.6)),
    (-7.2236, 0.3215, None),
    (-34.9507, 2.95, (1.713, 53.9)),
    (-5.9817, 0.15, None),
    (4.3816, 2.85, (1.53389, 56)),  # 10
    (-6.95, 1.0, None),
    (-6.7408, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 1.3048, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 7.942146e-03, 1.3803461e-02, 4.6492338e-02, -5.2669552e-02, 2.2268519e-02, -3.540926e-03),
    7: (-1.0, -9.5408455e-04, 3.3621685e-02, -1.0268286e-03, -7.079605e-03, 2.5885858e-03, -2.6012726e-04),
    10: (-1.0, -9.9950858e-04, 2.5969486e-03, -1.6254274e-03, 6.9493378e-04, -1.6952223e-04, 1.9283213e-05),
    11: (-1.0, 2.9535498e-03, -5.0686743e-03, 3.9610333e-03, -1.7715462e-03, 4.0655844e-04, -3.3836578e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176305B2/example-12")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
