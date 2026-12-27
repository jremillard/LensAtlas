"""US8390940B2/embodiment-7: miniature camera lens, 6 elements, 2.73 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.73 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.18786, 0.479, (1.544, 55.9)),  # 1
    (-40.9606, 0.08, None),
    (INF, -0.03, None),  # 3: stop
    (2.64246, 0.18, (1.65, 21.4)),
    (1.30288, 0.171, None),  # 5
    (16.8484, 0.273, (1.544, 55.9)),
    (-17.4719, 0.116, None),
    (-6.7685, 0.242, (1.633, 23.4)),
    (-19.2308, 0.222, None),
    (-4.0602, 0.443, (1.544, 55.9)),  # 10
    (-0.66565, 0.198, None),
    (-2.18563, 0.22, (1.544, 55.9)),
    (0.94081, 0.3, None),
    (INF, 0.242, (1.517, 64.2)),
    (INF, 0.216, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.546349, 3.05713e-02, 2.26096e-02, -1.23903e-01, 2.5663e-01, -3.40305e-01, 0.0, 0.0),
    2: (-90.0, 1.07855e-01, -1.50136e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-19.8018, 1.14208e-01, 8.19041e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-4.76446, 1.1068e-01, 1.95196e-01, 4.9003e-01, -2.25502e+00, 3.98115e+00, 0.0, 0.0),
    6: (-90.0, -1.70694e-01, -1.01089e-01, -9.1542e-02, -7.53512e-01, 3.92659e-01, 0.0, 0.0),
    7: (50.0, -2.68926e-01, -2.35734e-01, 1.56508e-01, -6.87952e-01, -9.6109e-01, 0.0, 0.0),
    8: (39.7062, -4.64583e-01, -4.28981e-01, 4.857e-01, 1.19032e-01, -1.07431e+00, 0.0, 0.0),
    9: (50.0, -2.96083e-01, -1.27969e-01, -9.58955e-03, 1.49976e-01, 1.97644e-01, 0.0, 0.0),
    10: (14.0335, -6.47509e-02, -1.5277e-01, 1.56259e+00, -5.42538e+00, 8.98309e+00, -7.68275e+00, 2.65073e+00),
    11: (-3.3926, -2.0627e-01, 4.46517e-02, 6.51562e-01, -6.10527e-01, -1.48836e-01, 3.6687e-01, -1.15432e-01),
    12: (-30.9637, -5.06979e-01, 7.267e-01, -6.37662e-01, 3.83099e-01, -1.46422e-01, 3.1437e-02, -2.87205e-03),
    13: (-10.0397, -3.04985e-01, 3.50458e-01, -3.16052e-01, 1.79774e-01, -6.43551e-02, 1.29203e-02, -1.09045e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8390940B2/embodiment-7")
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
