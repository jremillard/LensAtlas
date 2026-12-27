"""US9557534B1/embodiment-3: wide-angle lens, 6 elements, 3.9 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.9 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.464, 0.493, (1.544, 55.9)),  # 1
    (1.901, 1.706, None),
    (-11.414, 1.544, (1.535, 55.7)),
    (-4.309, 0.144, None),
    (INF, -0.094, None),  # 5: stop
    (3.413, 1.422, (1.535, 55.7)),
    (-2.554, 0.1, None),
    (-25.984, 0.33, (1.639, 23.5)),
    (2.6, 0.349, None),
    (12.117, 0.794, (1.544, 55.9)),  # 10
    (-4.362, 1.73, None),
    (-3.854, 0.639, (1.544, 55.9)),
    (8.115, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.242, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.76, -5.9821e-03, -7.8636e-04, 9.1469e-05, -1.9732e-06, 0.0, 0.0, 0.0),
    2: (-0.76013, 3.1683e-03, -7.2182e-04, -1.0439e-05, 9.6787e-05, -3.1044e-05, 0.0, 0.0),
    3: (-74.048, -1.807e-02, 1.1318e-03, -1.1745e-03, 3.0767e-04, -1.4062e-05, 0.0, 0.0),
    4: (-7.4648, -1.5761e-02, 4.1289e-03, -5.0335e-04, 1.7302e-04, 9.0843e-05, 0.0, 0.0),
    6: (1.983, -7.4581e-03, 1.8608e-03, -4.8171e-03, 2.8924e-03, -9.173e-04, 0.0, 0.0),
    7: (-0.26676, 2.6862e-02, -2.6026e-02, 1.2644e-02, -3.8804e-03, 4.7483e-04, 0.0, 0.0),
    8: (-71.058, -6.3062e-02, 4.4689e-02, -3.716e-02, 1.9139e-02, -5.7209e-03, 7.8196e-04, 0.0),
    9: (-13.71, 2.0877e-03, 1.1185e-02, -6.5974e-03, 2.2347e-03, -4.3328e-04, 4.4802e-05, 0.0),
    10: (-29.218, -1.012e-02, 2.9431e-03, -1.3919e-03, 1.0839e-03, -2.708e-04, 1.6499e-05, 0.0),
    11: (1.8561, 3.3766e-03, -3.674e-03, 2.9088e-03, -1.4387e-03, 5.0653e-04, -5.9141e-05, 0.0),
    12: (0.30014, -2.0155e-02, -1.7001e-03, 2.5197e-03, -8.0035e-04, 1.5137e-04, -1.4345e-05, 5.1916e-07),
    13: (-57.462, -3.3944e-03, -3.5283e-03, 1.2354e-03, -2.395e-04, 2.6069e-05, -1.4947e-06, 3.6019e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557534B1/embodiment-3")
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
