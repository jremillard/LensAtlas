"""US9201216B2/embodiment-5: miniature camera lens, 6 elements, 3.95 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.95 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.815, 0.324, (1.544, 55.9)),  # 1
    (1.312, 0.21, None),
    (INF, -0.165, None),  # 3: stop
    (1.279, 0.705, (1.544, 55.9)),
    (-83.333, 0.05, None),  # 5
    (-14.034, 0.265, (1.64, 23.3)),
    (4.961, 0.243, None),
    (4.246, 0.331, (1.544, 55.9)),
    (18.925, 0.463, None),
    (-2.627, 0.346, (1.64, 23.3)),  # 10
    (-4.226, 0.054, None),
    (2.019, 1.057, (1.544, 55.9)),
    (1.682, 0.4, None),
    (INF, 0.149, (1.517, 64.2)),
    (INF, 0.488, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.71338, -4.5615e-02, 3.1747e-02, -5.8733e-02, 6.3122e-02, -3.4201e-02, 6.685e-03, 0.0),
    2: (-3.4978, -6.0221e-02, -2.1672e-02, 3.5288e-02, -1.3977e-02, -4.6957e-03, -3.0303e-03, 0.0),
    4: (-2.2081, -4.0713e-02, 3.2269e-02, -1.5851e-02, -3.3801e-02, 6.0074e-02, -6.8581e-02, 0.0),
    5: (20.0, -1.1204e-02, 7.5034e-02, -4.5518e-01, 1.5169e-01, 3.203e-01, -1.9028e-01, 0.0),
    6: (-90.0, -4.6098e-02, 6.7e-02, -2.0294e-01, -2.3419e-01, 6.9624e-01, -3.1813e-01, 0.0),
    7: (-59.492, -3.2625e-03, 9.5013e-02, -3.3364e-01, 6.5015e-01, -5.8346e-01, 2.0805e-01, 0.0),
    8: (14.497, -7.2181e-02, -2.076e-01, 4.573e-01, -5.508e-01, -6.6592e-02, 5.405e-01, -2.9813e-01),
    9: (-50.0, 2.5804e-02, -2.3297e-01, 3.6894e-01, -3.7628e-01, 1.6139e-01, -1.4838e-02, 0.0),
    10: (-33.211, 8.2418e-02, -3.0554e-01, 7.1652e-01, -1.335e+00, 1.4017e+00, -7.7077e-01, 1.6782e-01),
    11: (-1.0, -1.3986e-01, 4.2997e-01, -6.8791e-01, 5.9808e-01, -2.9889e-01, 7.7503e-02, -7.8904e-03),
    12: (-35.748, -1.4883e-01, 4.6717e-02, -7.9686e-03, 4.8304e-04, 1.9893e-04, -1.0067e-05, -5.8574e-06),
    13: (-5.4766, -6.9004e-02, 2.2272e-02, -5.0533e-03, 5.2868e-04, -1.6539e-05, -4.2936e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201216B2/embodiment-5")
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
