"""US9632286B2/embodiment-5: miniature camera lens, 4 elements, 2.325 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 6000.0
STOP = 1
EPD = 2.325 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.0214, None),  # 1: stop
    (1.67084, 0.44308, (1.544, 56.09)),
    (-21.58531, 0.28278, None),
    (24.06972, 0.18, (1.642, 22.46)),
    (7.38982, 0.14956, None),  # 5
    (-0.92975, 0.43291, (1.544, 56.09)),
    (-0.75964, 0.04596, None),
    (1.38293, 0.57352, (1.544, 56.09)),
    (0.90752, 0.27054, None),
    (INF, 0.22, (1.517, 64.13)),  # 10
    (INF, 0.68, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-24.1115, 4.241619e-01, -9.931369e-01, -3.155556e+00, 1.819523e+01, -2.916756e+01, 0.0, 0.0, 0.0, 0.0),
    3: (-0.00000000000897, -5.072498e-01, 1.449952e+00, -1.140515e+01, 3.723216e+01, -5.399625e+01, 2.453947e+01, 0.0, 0.0, 0.0),
    4: (0.0, -9.982605e-01, 3.05933e+00, -3.295404e+01, 1.320933e+02, -2.089202e+02, 1.165926e+02, 0.0, 0.0, 0.0),
    5: (-0.191248, -3.949005e-01, 3.194517e+00, -1.979587e+01, 5.053033e+01, -5.48001e+01, 2.135825e+01, 0.0, 0.0, 0.0),
    6: (-0.004292494, 9.883008e-01, 3.519829e+00, -1.942998e+01, 3.835298e+01, -3.437227e+01, 1.222138e+01, 0.0, 0.0, 0.0),
    7: (-4.483884, -5.760551e-01, 2.444129e+00, -1.253424e+01, 5.190505e+01, -1.369031e+02, 2.28543e+02, -2.374043e+02, 1.409133e+02, -3.635935e+01),
    8: (0.0, -1.684271e-01, -1.614884e+00, 4.595513e+00, -6.918888e+00, 5.736184e+00, -2.081947e+00, -3.279818e-01, 5.082399e-01, -1.152344e-01),
    9: (-2.434696, -3.714594e-01, 2.693021e-01, -6.317155e-02, -1.047034e-01, 1.157767e-01, -5.269062e-02, 1.170667e-02, -1.044706e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9632286B2/embodiment-5")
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
