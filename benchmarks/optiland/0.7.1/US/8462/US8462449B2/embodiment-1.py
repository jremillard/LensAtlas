"""US8462449B2/embodiment-1: miniature camera lens, 3 elements, 4.37 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.37 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.134, None),  # 1: stop
    (1.80792, 0.657, (1.544, 55.9)),
    (53.9695, 0.746, None),
    (-0.55364, 0.285, (1.634, 23.8)),
    (-0.87864, 0.073, None),  # 5
    (2.69835, 2.31, (1.535, 56.3)),
    (-18.0719, 0.6, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 0.712, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-9.25079, 1.61459e-01, -1.8501e-01, 1.17771e-01, -1.28998e-01, 1.87062e-02),
    3: (0.0, -7.80223e-02, -2.04375e-01, 2.11598e-01, -1.64901e-01, 0.0),
    4: (-1.21057, 8.57517e-02, -6.22454e-02, 3.89978e-01, -9.94783e-02, -1.95944e-01),
    5: (-1.36572, -4.87802e-02, 3.15433e-01, -7.47962e-02, 4.00796e-02, -3.80479e-02),
    6: (-40.9976, -1.1862e-02, 5.08726e-03, -1.49233e-03, 2.9341e-04, -2.44457e-05),
    7: (-1.0, -1.56659e-02, 5.45353e-04, 1.19807e-04, -3.9906e-05, 2.45702e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8462449B2/embodiment-1")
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
