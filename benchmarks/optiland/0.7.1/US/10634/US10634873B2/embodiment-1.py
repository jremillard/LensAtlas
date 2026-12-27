"""US10634873B2/embodiment-1: miniature camera lens, 4 elements, 2.4 mm, f/1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 2.4 / 1.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.281, None),  # 1: stop
    (1.274, 0.453, (1.594, 26)),
    (3.048, 0.394, None),
    (-16.319, 0.328, (1.634, 20.4)),
    (-23.157, 0.238, None),  # 5
    (-1.035, 0.37, (1.634, 20.4)),
    (-0.801, 0.022, None),
    (1.362, 0.453, (1.634, 20.4)),
    (0.941, 0.5, None),
    (INF, 0.145, (1.508, 64.2)),  # 10
    (INF, 0.492, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3621, 5.29e-02, 1.9592e-01, -7.904e-02, -1.4209e+00, 3.3859e+00, -2.4674e+00, 0.0),
    3: (9.8527, -5.1945e-02, -1.859e-01, 7.7172e-01, -3.5484e+00, 6.3995e+00, -6.2229e+00, 2.3645e+00),
    4: (-62.427, -3.6923e-01, 7.1742e-01, -7.1766e+00, 3.1299e+01, -8.008e+01, 1.0372e+02, -5.0614e+01),
    5: (10.348, -3.4642e-01, 1.129e+00, -6.308e+00, 1.8207e+01, -2.8507e+01, 2.197e+01, -5.7753e+00),
    6: (0.18953, 2.3972e-01, 6.0228e-01, -7.3869e+00, 2.7483e+01, -4.454e+01, 3.395e+01, -9.725e+00),
    7: (-7.3447, -1.4078e+00, 5.0381e+00, -1.4183e+01, 2.5531e+01, -2.5622e+01, 1.3254e+01, -2.7856e+00),
    8: (-0.68788, -5.5202e-01, 5.5329e-01, -4.2818e-01, 2.1197e-01, -6.1912e-02, 9.7621e-03, -6.4485e-04),
    9: (-4.8628, -2.6074e-01, 2.6091e-01, -1.9719e-01, 9.3754e-02, -2.7309e-02, 4.4423e-03, -3.051e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10634873B2/embodiment-1")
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
