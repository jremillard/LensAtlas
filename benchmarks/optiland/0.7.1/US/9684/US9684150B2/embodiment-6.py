"""US9684150B2/embodiment-6: miniature camera lens, 5 elements, 2.209 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.209 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.011, None),  # 1: stop
    (6.206854657, 0.468, (1.544, 55.53)),
    (-1.616269652, 0.0, None),
    (INF, 0.025, None),
    (6.636968173, 0.3, (1.636, 23.89)),  # 5
    (1.179304517, 0.123, None),
    (2.040054702, 0.487, (1.544, 55.53)),
    (-27.65286704, 0.149, None),
    (-1.269501904, 0.601, (1.544, 55.53)),
    (-0.613362495, 0.025, None),  # 10
    (1.017418082, 0.32, (1.642, 22.46)),
    (0.518342213, 0.372, None),
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-89.99999, -7.521938e-03, 6.824657e-02, -1.94546e+00, 4.288723e+00, 9.509888e+00, -4.468135e+01, 2.44192e+01, 3.562005e+01),
    3: (3.283235, 7.359727e-01, -3.022971e+00, 9.175496e+00, -1.620823e+01, 1.327148e+01, -3.424434e+00, 3.663105e+00, 0.0),
    5: (-89.76833, 2.878814e-01, -3.001331e+00, 1.305175e+01, -3.166391e+01, 3.21865e+01, -3.152712e+00, -1.030583e+01, 0.0),
    6: (-2.155152, -5.54057e-01, 1.629312e-01, 4.056583e+00, -1.462135e+01, 2.101989e+01, -1.267465e+01, 2.111782e+00, 0.0),
    7: (-29.6686, 1.379872e-01, -2.009886e+00, 5.919263e+00, -1.071696e+01, 1.256156e+01, -7.397207e+00, 1.356465e+00, 0.0),
    8: (-89.99498, 1.987619e-02, 3.402836e-01, -2.078229e+00, 2.89047e+00, -1.582764e+00, 1.764704e-01, 1.157762e-01, 0.0),
    9: (0.4022092, 4.252486e-01, 3.140912e-01, -3.638896e-01, -2.556758e+00, 6.889024e+00, -6.52235e+00, 2.232256e+00, 0.0),
    10: (-2.6995, -1.764889e-01, 5.28023e-01, -1.331801e+00, 1.890863e+00, -7.246761e-01, -4.728985e-01, 3.170624e-01, 0.0),
    11: (-13.45587, 2.351024e-01, -8.444606e-01, 1.051604e+00, -7.890996e-01, 3.345425e-01, -6.974297e-02, 3.983163e-03, 0.0),
    12: (-4.746877, -1.814758e-02, -2.140491e-01, 2.895671e-01, -2.160525e-01, 9.372459e-02, -2.209037e-02, 2.17136e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9684150B2/embodiment-6")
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
