"""US9268116B2/embodiment-3: miniature camera lens, 6 elements, 3.8 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.8 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.302, None),  # 1: stop
    (1.63, 0.529, (1.565, 58)),
    (8.54, 0.178, None),
    (-4.322, 0.23, (1.65, 21.4)),
    (-16.34, 0.154, None),  # 5
    (2.464, 0.22, (1.65, 21.4)),
    (2.297, 0.305, None),
    (-100.0, 0.435, (1.544, 55.9)),
    (-26.372, 0.232, None),
    (-3.801, 0.451, (1.535, 55.7)),  # 10
    (-1.159, 0.158, None),
    (42.485, 0.787, (1.535, 55.7)),
    (1.332, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.424, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-8.0547, 2.3656e-01, -2.6842e-01, 4.2966e-01, -5.4345e-01, 4.1968e-01, -1.4532e-01),
    3: (-1.0, -1.88e-02, -5.9563e-02, 2.6364e-01, -5.8416e-01, 6.0304e-01, -2.5082e-01),
    4: (0.60413, 4.3472e-02, -2.6734e-02, 1.7827e-01, -4.8321e-01, 5.7464e-01, -2.5509e-01),
    5: (-30.0, -1.6158e-02, 1.1228e-01, -1.2621e-01, -7.4662e-02, 2.4892e-01, -1.4919e-01),
    6: (1.6048, -2.4823e-01, 6.9329e-02, -2.3613e-01, 1.9929e-01, -1.9173e-01, 9.6073e-02),
    7: (3.0, -1.8523e-01, -2.2977e-03, -4.6234e-02, 3.522e-03, 1.2148e-02, -8.0536e-04),
    8: (0.0, -1.0173e-01, -2.7791e-02, 6.9287e-02, -2.855e-02, 8.981e-04, 5.0259e-03),
    9: (-10.92, -5.5131e-02, -9.4376e-02, -2.7371e-02, 5.0445e-02, -1.6368e-04, -2.6041e-03),
    10: (0.40632, 1.5093e-01, -2.9416e-02, -1.4399e-01, 1.3773e-01, -5.0099e-02, 6.1875e-03),
    11: (-4.6987, -8.1682e-02, 1.866e-01, -1.0734e-01, 3.0925e-02, -4.8953e-03, 3.3156e-04),
    12: (0.0, -1.3853e-01, 1.0607e-02, 2.5646e-02, -8.4316e-03, 7.7498e-04, 8.0095e-07),
    13: (-6.8336, -7.6688e-02, 2.8127e-02, -8.5261e-03, 1.6263e-03, -1.8439e-04, 9.0196e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9268116B2/embodiment-3")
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
