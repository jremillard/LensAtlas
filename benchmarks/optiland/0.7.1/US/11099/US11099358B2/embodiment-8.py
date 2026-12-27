"""US11099358B2/embodiment-8: wide-angle lens, 6 elements, 2.49 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.49 / 1.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.946, 0.314, (1.545, 56.1)),  # 1
    (4.329, 0.55, None),
    (INF, -0.02, None),  # 3: stop
    (2.807, 0.931, (1.544, 56)),
    (-1.388, -0.144, None),  # 5
    (INF, 0.174, None),
    (2.916, 0.24, (1.64, 22)),
    (1.433, 0.379, None),
    (-8.733, 1.114, (1.544, 56)),
    (-0.941, 0.035, None),  # 10
    (-7.931, 0.3, (1.6, 28.5)),
    (-12.301, 0.197, None),
    (-8.962, 0.32, (1.583, 30.7)),
    (1.188, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.289, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (45.247, 2.4365e-01, -1.8365e-01, 1.2406e-01, -6.8694e-02, 1.8876e-02, -1.7128e-03, 0.0, 0.0),
    2: (-81.143, 4.909e-01, -2.7233e-01, 2.8426e-02, 6.9988e-01, -1.1055e+00, 5.1025e-01, 0.0, 0.0),
    4: (-0.16961, 3.7838e-02, 1.6128e-03, -2.8862e-01, 4.885e-01, -5.5309e-01, 0.0, 0.0, 0.0),
    5: (-1.9779, 1.0485e-02, -1.4103e-01, 1.9106e-02, -3.1539e-02, -1.9365e-02, 0.0, 0.0, 0.0),
    7: (-14.985, -2.5981e-01, 5.0569e-01, -1.4304e+00, 2.2781e+00, -2.2003e+00, 9.2249e-01, 0.0, 0.0),
    8: (-3.793, -2.7949e-01, 5.7874e-01, -1.0336e+00, 1.1503e+00, -7.4547e-01, 2.1604e-01, 0.0, 0.0),
    9: (17.479, 5.505e-02, 6.9873e-03, -2.544e-02, 2.3845e-02, -1.3168e-02, 2.0812e-03, 1.0603e-04, 0.0),
    10: (-1.0746, 1.5475e-01, 1.7524e-01, -6.0006e-01, 6.7284e-01, -4.0477e-01, 1.3227e-01, -1.81e-02, 0.0),
    11: (17.23, -3.3121e-01, 9.9727e-01, -1.3855e+00, 1.0219e+00, -4.4884e-01, 1.0153e-01, -7.5814e-03, 0.0),
    12: (-55.504, -3.2557e-01, 7.4354e-01, -7.6695e-01, 4.0953e-01, -1.1868e-01, 1.7808e-02, -1.0877e-03, 0.0),
    13: (10.538, -9.0818e-02, -7.0219e-02, 9.4141e-02, -3.4269e-02, 5.2545e-03, -2.6688e-04, -5.2096e-06, 0.0),
    14: (-0.94665, -3.6791e-01, 2.3046e-01, -1.2045e-01, 4.6331e-02, -1.2052e-02, 1.9505e-03, -1.7492e-04, 6.6024e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099358B2/embodiment-8")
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
