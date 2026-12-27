"""US10663693B2/embodiment-8: miniature camera lens, 7 elements, 4.21 mm, f/1.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.21 / 1.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.5, None),  # 1: stop
    (1.992, 0.733, (1.518, 63.5)),
    (8.756, 0.03, None),
    (2.986, 0.156, (1.671, 19.3)),
    (2.171, 0.347, None),  # 5
    (INF, 0.081, None),
    (3.518, 0.2, (1.671, 19.3)),
    (2.669, 0.131, None),
    (4.527, 0.577, (1.544, 55.9)),
    (16.259, 0.373, None),  # 10
    (100.0, 0.323, (1.55, 50)),
    (7.942, 0.085, None),
    (1.433, 0.317, (1.544, 55.9)),
    (3.697, 0.588, None),
    (1.577, 0.282, (1.544, 55.9)),  # 15
    (0.908, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.0424, 1.2407e-02, 9.5681e-03, -1.042e-02, 4.0177e-03, 1.618e-04, -5.49e-04, 0.0, 0.0, 0.0),
    3: (33.506, -2.2197e-02, -1.2676e-02, 2.4959e-02, -2.1939e-02, 8.8005e-03, -1.7184e-03, 0.0, 0.0, 0.0),
    4: (-1.5532, -5.4258e-02, 2.9626e-02, -1.4929e-02, 2.2328e-02, -1.3361e-02, 2.9423e-03, 0.0, 0.0, 0.0),
    5: (-0.92701, -4.3182e-02, 3.2849e-02, -1.7314e-02, 1.5131e-02, -4.6755e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-53.417, 1.2247e-02, -1.0986e-01, 1.3797e-01, -1.4514e-01, 6.9308e-02, -1.155e-02, 0.0, 0.0, 0.0),
    8: (-24.032, -1.8835e-02, -7.951e-02, 1.4953e-01, -1.6898e-01, 8.4364e-02, -1.4223e-02, 0.0, 0.0, 0.0),
    9: (-23.333, -4.7959e-02, -4.8034e-02, 1.2751e-01, -1.2235e-01, 5.4476e-02, -9.0006e-03, 0.0, 0.0, 0.0),
    10: (62.866, -3.0805e-02, -3.608e-02, 1.155e-02, 7.3846e-03, -6.6742e-03, 1.3373e-03, 0.0, 0.0, 0.0),
    11: (-90.0, 1.6237e-02, -2.2501e-02, 2.8919e-02, -4.9367e-02, 3.1673e-02, -9.2496e-03, 1.0303e-03, 0.0, 0.0),
    12: (7.7159, -2.755e-01, 2.2793e-01, -1.0691e-01, 1.0353e-02, 9.1617e-03, -3.0166e-03, 2.7071e-04, 0.0, 0.0),
    13: (-2.6509, -2.9747e-02, 5.6389e-02, -1.7088e-01, 1.6083e-01, -9.2986e-02, 3.5494e-02, -8.6163e-03, 1.1975e-03, -7.1869e-05),
    14: (-82.234, 3.4764e-01, -3.9007e-01, 2.0575e-01, -6.7876e-02, 1.3297e-02, -1.0418e-03, -1.036e-04, 2.6266e-05, -1.4455e-06),
    15: (-13.324, -3.8913e-01, 2.2839e-01, -9.392e-02, 3.2325e-02, -8.2437e-03, 1.3945e-03, -1.4602e-04, 8.5662e-06, -2.1546e-07),
    16: (-5.117, -2.4798e-01, 1.6662e-01, -8.2271e-02, 2.8563e-02, -6.6058e-03, 9.786e-04, -8.8376e-05, 4.3997e-06, -9.1876e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10663693B2/embodiment-8")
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
