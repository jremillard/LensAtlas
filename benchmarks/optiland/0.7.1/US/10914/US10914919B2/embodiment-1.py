"""US10914919B2/embodiment-1: miniature camera lens, 7 elements, 5.7 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.7 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.733, 1.153, (1.518, 63.5)),  # 1
    (-7.302, -0.02, None),
    (INF, 0.197, None),  # 3: stop
    (-197.547, 0.16, (1.614, 26)),
    (2.826, 0.231, None),  # 5
    (20.126, 0.288, (1.582, 30.2)),
    (4.785, 0.413, None),
    (29.824, 0.176, (1.639, 23.5)),
    (-9.968, 0.094, None),
    (-13.723, 0.288, (1.669, 19.5)),  # 10
    (-13.611, 1.164, None),
    (4.187, 0.393, (1.511, 56.8)),
    (1.948, 0.417, None),
    (55.427, 0.262, (1.669, 19.5)),
    (30.488, 0.2, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.175, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.20067, 2.3233e-04, 5.0086e-03, -4.1625e-03, 2.102e-03, -3.6601e-04, 0.0, 0.0),
    2: (-52.549, 8.168e-03, 2.8129e-02, -3.3184e-02, 1.8484e-02, -5.3397e-03, 6.3788e-04, 0.0),
    4: (90.0, -1.3503e-01, 3.6875e-01, -4.1651e-01, 2.5821e-01, -8.5111e-02, 1.1714e-02, 0.0),
    5: (-13.439, -1.1323e-01, 3.8769e-01, -3.3553e-01, 1.6615e-01, -2.8846e-02, 0.0, 0.0),
    6: (18.873, -3.3296e-02, 1.2358e-01, -1.3178e-02, -3.5493e-02, 2.1023e-02, -4.8266e-04, 0.0),
    7: (10.905, -2.6052e-02, 1.785e-02, 4.1158e-02, -7.597e-02, 3.0554e-02, -3.0262e-03, 0.0),
    8: (56.384, -2.6407e-02, -2.9253e-01, 5.3257e-01, -7.1102e-01, 4.8059e-01, -1.3167e-01, 7.2896e-04),
    9: (35.835, 3.4657e-02, -1.4973e-01, 3.4754e-01, -4.5758e-01, 2.8952e-01, -6.6796e-02, 0.0),
    10: (85.541, -6.4355e-02, 1.5954e-01, -8.5986e-02, -9.6937e-04, 1.51e-02, -3.5101e-03, 0.0),
    11: (82.762, -9.4093e-02, 1.1973e-01, -1.1958e-01, 9.601e-02, -4.3168e-02, 7.9527e-03, 0.0),
    12: (-15.373, -1.6215e-01, 5.9e-02, -6.404e-03, -2.5408e-03, 9.5108e-04, -6.7622e-05, -4.3416e-06),
    13: (-1.7678, -1.8806e-01, 9.7173e-02, -4.2071e-02, 1.3288e-02, -2.8999e-03, 3.8511e-04, -2.2339e-05),
    14: (62.828, -1.2417e-01, 1.2985e-01, -8.5032e-02, 3.284e-02, -7.0764e-03, 7.9669e-04, -3.6782e-05),
    15: (71.944, -1.7386e-01, 1.654e-01, -9.6582e-02, 3.3416e-02, -6.4525e-03, 6.4589e-04, -2.6172e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914919B2/embodiment-1")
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
