"""US11828910B2/embodiment-11: wide-angle lens, 5 elements, 2.55 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.55 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.042, None),  # 1: stop
    (2.572, 0.664, (1.613, 59)),
    (-13.704, 0.06, None),
    (INF, 0.149, None),
    (7.199, 0.2, (1.669, 19.5)),  # 5
    (13.878, 0.174, None),
    (-2.377, 0.2, (1.634, 23.8)),
    (9.278, 0.143, None),
    (2.035, 0.735, (1.546, 51.5)),
    (-0.887, 0.08, None),  # 10
    (2.886, 0.342, (1.545, 56)),
    (0.615, 0.6, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-26.8, 1.2264e-01, -4.5081e-01, 7.6557e-01, -2.2365e+00, 5.5759e+00, -6.7802e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -3.3233e-01, -6.8305e-02, 4.1345e-02, 2.6614e-01, 6.3271e-01, -9.8635e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -3.0956e-01, -7.6903e-01, -1.7512e+00, 1.2715e+01, -1.786e+01, 8.106e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (35.596, 5.0429e-01, -3.268e+00, 8.687e+00, -1.4092e+01, 1.5506e+01, -1.0456e+01, 3.1588e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-2.0801, 1.0271e+00, -4.0045e+00, 9.6451e+00, -1.3845e+01, 1.1059e+01, -4.2285e+00, 4.124e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-1.0, 7.8518e-02, -7.4554e-01, 9.2016e-01, 2.6566e-02, -9.5717e-01, 7.3834e-01, -1.6677e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-0.3246, -5.2559e-01, 1.7177e+00, -4.1206e+00, 7.3493e+00, -9.5947e+00, 8.9964e+00, -5.9452e+00, 2.6687e+00, -7.6459e-01, 1.249e-01, -8.7937e-03, 0.0, 0.0),
    10: (-1.0795, 1.4166e-01, 2.5427e-01, -6.4586e-01, 2.1643e+00, -3.8392e+00, 3.8118e+00, -2.3529e+00, 9.4697e-01, -2.4997e-01, 4.1862e-02, -4.0432e-03, 1.7181e-04, 0.0),
    11: (0.0, -9.8548e-01, 1.7536e+00, -2.345e+00, 2.7431e+00, -2.8009e+00, 2.2499e+00, -1.3134e+00, 5.3928e-01, -1.5322e-01, 2.9446e-02, -3.6513e-03, 2.6366e-04, -8.4224e-06),
    12: (-0.97743, -1.5694e+00, 2.7764e+00, -3.9849e+00, 4.2872e+00, -3.383e+00, 1.942e+00, -8.0853e-01, 2.4282e-01, -5.1912e-02, 7.6886e-03, -7.4859e-04, 4.3044e-05, -1.1064e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11828910B2/embodiment-11")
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
