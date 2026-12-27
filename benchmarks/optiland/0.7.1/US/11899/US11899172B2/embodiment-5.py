"""US11899172B2/embodiment-5: miniature camera lens, 5 elements, 3.44 mm, f/1.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 3
EPD = 3.44 / 1.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.09, 0.4, (1.617, 23.5)),  # 1
    (-2.017, 0.392, None),
    (INF, -0.362, None),  # 3: stop
    (2.35, 0.55, (1.634, 20.4)),
    (1.617, 0.315, None),  # 5
    (INF, 0.3, None),
    (4.139, 0.841, (1.617, 23.5)),
    (-5.402, 1.025, None),
    (-1.289, 0.42, (1.634, 20.4)),
    (-1.451, 0.03, None),  # 10
    (1.639, 0.72, (1.634, 20.4)),
    (1.391, 0.7, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.287, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 5.1854e-02, -5.4329e-03, 4.14e-03, -1.4628e-03, 2.4393e-04, -3.5434e-05, 8.3616e-06, -9.7197e-07, 0.0),
    2: (-1.0, 1.3704e-01, -1.0352e-01, 1.1343e-01, -8.8739e-02, 4.6434e-02, -1.4999e-02, 2.6787e-03, -2.0024e-04, 0.0),
    4: (-1.8907, -1.9118e-02, 1.3558e-02, -8.8502e-03, 4.0217e-03, -1.1942e-03, 1.4144e-04, 0.0, 0.0, 0.0),
    5: (-8.001, 7.8597e-04, -1.6145e-02, 1.1101e-02, -9.192e-03, 4.2309e-03, -1.0297e-03, 1.0761e-04, 0.0, 0.0),
    7: (0.0, -2.3317e-02, 1.5384e-02, -2.9718e-02, 2.5399e-02, -1.468e-02, 4.6109e-03, -6.429e-04, 2.7719e-05, 0.0),
    8: (-4.8421, -1.0482e-02, 6.0435e-03, -1.4767e-02, 1.1797e-02, -6.7709e-03, 2.5424e-03, -5.1638e-04, 4.4004e-05, 0.0),
    9: (-4.958, 5.75e-02, -2.3535e-01, 3.155e-01, -2.5743e-01, 1.4383e-01, -5.1828e-02, 1.1125e-02, -1.2573e-03, 5.4381e-05),
    10: (-1.0, 5.5205e-02, -5.9424e-02, 5.7647e-02, -3.3361e-02, 1.3144e-02, -1.8796e-03, -4.2172e-04, 1.5967e-04, -1.3352e-05),
    11: (-1.0, -2.3356e-01, 1.4886e-01, -8.8445e-02, 3.8916e-02, -1.1942e-02, 2.476e-03, -3.2948e-04, 2.5505e-05, -8.7985e-07),
    12: (-1.0, -2.0079e-01, 1.1218e-01, -5.6557e-02, 2.151e-02, -5.7889e-03, 1.0508e-03, -1.2136e-04, 8.0018e-06, -2.28e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11899172B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
