"""US9606328B2/embodiment-3: wide-angle lens, 7 elements, 3.62 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.62 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.36, 0.32, (1.544, 55.9)),  # 1
    (3.321, 0.086, None),
    (INF, -0.017, None),  # 3: stop
    (2.154, 0.378, (1.544, 55.9)),
    (17.49, 0.05, None),  # 5
    (7.518, 0.24, (1.639, 23.5)),
    (3.692, 0.305, None),
    (27.833, 0.714, (1.544, 55.9)),
    (-4.777, 0.162, None),
    (-1.754, 0.301, (1.639, 23.5)),  # 10
    (-3.533, 0.051, None),
    (1.835, 0.686, (1.544, 55.9)),
    (4.666, 0.518, None),
    (1.579, 0.612, (1.535, 55.7)),
    (1.084, 0.64, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.169, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.0388, -2.0345e-02, 4.3482e-02, -3.7139e-02, 2.1072e-02, 3.3979e-03, -5.8158e-03, 0.0),
    2: (-40.479, -1.0622e-01, 1.155e-01, 8.1632e-03, -1.6401e-01, 1.9207e-01, -8.4909e-02, 0.0),
    4: (-12.202, -1.1226e-01, 8.0254e-02, -1.3731e-01, 1.9577e-02, 2.0689e-01, -2.4224e-01, 0.0),
    5: (39.86, -6.3895e-02, -1.0958e-01, 1.117e-01, -8.7544e-02, 1.3522e-02, -2.0739e-02, 0.0),
    6: (41.242, -1.3085e-02, -1.2807e-02, 3.9027e-03, -3.9306e-02, 2.0635e-02, -1.1133e-02, 0.0),
    7: (-1.9093, 7.1973e-03, -2.4305e-03, -1.0553e-02, -8.9745e-03, 7.4779e-06, 0.0, 0.0),
    8: (28.779, -4.9661e-02, -1.1104e-02, -1.7323e-02, -5.52e-03, 1.302e-02, 0.0, 0.0),
    9: (11.4, -9.9347e-02, -2.3334e-01, 6.9474e-01, -9.0971e-01, 6.9902e-01, -3.0184e-01, 5.5578e-02),
    10: (0.64893, -7.4258e-02, 6.6002e-02, 2.2187e-01, -2.4071e-01, 9.7043e-02, -1.4196e-02, 0.0),
    11: (-1.1417, -1.5214e-01, 1.8219e-01, -7.9956e-02, 2.2186e-02, -4.8422e-03, 5.6203e-04, 0.0),
    12: (-8.3116, 5.3473e-02, -4.8425e-02, 1.9203e-02, -5.8116e-03, 1.0084e-03, -6.7875e-05, 0.0),
    13: (-1.8332, 6.3765e-02, -4.2536e-02, 1.1102e-02, -1.7475e-03, 1.5769e-04, -6.0019e-06, 0.0),
    14: (-2.685, -1.8475e-01, 5.098e-02, -7.2147e-03, 6.7638e-04, -4.8856e-05, 2.5358e-06, -6.3555e-08),
    15: (-2.36, -1.3477e-01, 5.6824e-02, -1.6122e-02, 2.6621e-03, -2.4417e-04, 1.1551e-05, -2.1972e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606328B2/embodiment-3")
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
