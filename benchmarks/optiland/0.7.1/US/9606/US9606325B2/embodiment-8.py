"""US9606325B2/embodiment-8: miniature camera lens, 5 elements, 6.01 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.01 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.39, None),  # 1: stop
    (1.576, 0.755, (1.544, 55.9)),
    (-7.189, 0.047, None),
    (6.145, 0.25, (1.639, 23.5)),
    (1.748, 0.487, None),  # 5
    (-2.628, 0.25, (1.544, 55.9)),
    (-4.606, 1.334, None),
    (-8.46, 0.415, (1.639, 23.5)),
    (-3.842, 0.457, None),
    (7.092, 0.3, (1.544, 55.9)),  # 10
    (2.478, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.607, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.34441, 8.9764e-03, 1.2167e-02, -2.2948e-02, 2.4697e-02, -1.0205e-02, 0.0),
    3: (11.931, 8.364e-02, -1.6051e-01, 2.2945e-01, -1.6276e-01, 4.1145e-02, 0.0),
    4: (-53.276, 3.7982e-02, -1.5776e-01, 3.1342e-01, -2.3472e-01, 5.2096e-02, 0.0),
    5: (-2.5729, 8.5777e-03, 9.0547e-02, -1.5703e-01, 5.0203e-01, -3.5029e-01, 0.0),
    6: (0.00000062484, 1.1085e-01, 1.4175e-02, 2.1246e-02, 2.1352e-01, -1.8757e-01, 0.0),
    7: (7.4773, 1.2268e-01, 3.08e-02, 5.7032e-04, 1.2387e-01, -9.5695e-02, 6.3812e-05),
    8: (30.296, -2.4624e-02, -4.2625e-02, 1.0511e-02, 2.1431e-03, 2.541e-04, 0.0),
    9: (-13.446, -3.6196e-02, -5.0774e-02, 3.0767e-02, -9.8513e-03, 1.6311e-03, 0.0),
    10: (-16.711, -1.382e-01, 2.7731e-02, 1.4272e-02, -8.4474e-03, 1.1797e-03, 0.0),
    11: (0.063209, -1.9117e-01, 7.815e-02, -2.49e-02, 5.264e-03, -8.1005e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606325B2/embodiment-8")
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
