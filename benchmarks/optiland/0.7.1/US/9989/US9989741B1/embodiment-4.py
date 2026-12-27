"""US9989741B1/embodiment-4: camera lens, 5 elements, 10.69 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.69 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.442, None),  # 1: stop
    (3.861, 1.921, (1.545, 56.1)),
    (-7.41, 0.19, None),
    (-3.797, 1.948, (1.639, 23.3)),
    (-9.347, 0.05, None),  # 5
    (25.256, 0.4, (1.544, 56)),
    (21.101, 0.05, None),
    (4.213, 0.951, (1.614, 26)),
    (3.422, 0.31, None),
    (INF, 0.414, None),  # 10
    (19.868, 0.443, (1.544, 56)),
    (6.511, 1.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.02, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.090541, -2.2947e-03, 3.4578e-04, -6.2269e-04, 2.9838e-04, -8.7934e-05, 1.2744e-05, -7.0842e-07),
    3: (-7.795, 1.2366e-02, 9.7374e-04, -8.2587e-03, 6.4731e-03, -2.7933e-03, 6.3487e-04, -5.7767e-05),
    4: (-0.48954, 3.4012e-02, -6.0992e-03, -5.536e-03, 5.9158e-03, -2.7966e-03, 6.6752e-04, -6.3134e-05),
    5: (13.048, 2.3595e-02, -2.8048e-02, 3.8778e-02, -2.9353e-02, 1.1008e-02, -1.9983e-03, 1.4582e-04),
    6: (67.947, -6.3118e-03, -2.9458e-02, 7.4703e-02, -5.8183e-02, 1.9568e-02, -2.8292e-03, 1.4309e-04),
    7: (4.0739, -1.0778e-02, -6.0516e-02, 1.4987e-01, -1.4483e-01, 6.8034e-02, -1.5811e-02, 1.4937e-03),
    8: (-3.6243, 7.0161e-03, -5.3572e-02, 1.0203e-01, -1.004e-01, 4.7803e-02, -1.0612e-02, 8.6915e-04),
    9: (-2.2158, -1.3452e-02, 1.0699e-02, -1.5614e-02, 1.9093e-02, -1.7161e-02, 8.039e-03, -1.3544e-03),
    11: (-90.0, -1.1386e-01, 2.0377e-02, -5.347e-03, 1.0265e-02, -1.4202e-02, 7.0938e-03, -1.152e-03),
    12: (-47.573, -7.5427e-02, 1.247e-02, 6.4661e-03, -8.21e-03, 3.4407e-03, -6.2312e-04, 3.5957e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989741B1/embodiment-4")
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
