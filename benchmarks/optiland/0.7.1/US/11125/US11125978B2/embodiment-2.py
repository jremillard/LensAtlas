"""US11125978B2/embodiment-2: wide-angle lens, 7 elements, 5.81 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.81 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.16, 0.363, (1.639, 23.5)),  # 1
    (-10.524, 0.056, None),
    (2.666, 0.841, (1.544, 56)),
    (7.146, 0.236, None),
    (INF, 0.438, None),  # 5: stop
    (-36.826, 0.629, (1.544, 56)),
    (-5.335, -0.343, None),
    (INF, 0.598, None),
    (-6.535, 0.44, (1.669, 19.4)),
    (-26.591, 0.508, None),  # 10
    (-8.054, 0.608, (1.566, 37.4)),
    (11.824, 0.066, None),
    (2.22, 0.723, (1.544, 56)),
    (82.248, 1.13, None),
    (9.083, 0.65, (1.544, 56)),  # 15
    (2.162, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.277, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-56.241, 3.9811e-03, 8.7393e-04, -2.4142e-04, 3.275e-05, -1.4607e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-42.666, 9.461e-03, -1.9127e-04, -4.2967e-05, 1.0719e-05, 9.8362e-07, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0123, -1.9406e-03, 5.6364e-03, -4.5608e-03, 2.4304e-03, -8.73e-04, 1.5812e-04, -1.1472e-05, 0.0, 0.0),
    4: (1.3909, -7.5632e-03, -1.9185e-03, 3.3662e-03, -3.7459e-03, 1.6999e-03, -3.5849e-04, 2.9161e-05, 0.0, 0.0),
    6: (0.0, -1.459e-02, -8.1004e-04, -6.6599e-03, 9.2887e-03, -6.8333e-03, 2.487e-03, -3.6564e-04, 0.0, 0.0),
    7: (0.33599, -2.8309e-02, -7.3094e-03, 1.1168e-02, -6.5102e-03, 1.3688e-03, 4.4078e-05, -5.1766e-05, 0.0, 0.0),
    9: (0.0, -4.6236e-02, -3.0579e-03, 6.849e-03, 4.1325e-04, -2.8119e-03, 1.0711e-03, -1.3194e-04, 0.0, 0.0),
    10: (0.0, -1.6427e-02, -1.0827e-02, 1.106e-02, -4.9016e-03, 1.1493e-03, -1.5508e-04, 1.112e-05, 0.0, 0.0),
    11: (-4.6333, 2.139e-02, -1.2997e-02, 2.7319e-03, -4.1932e-05, -5.3376e-05, -3.849e-06, 2.4982e-06, -1.8476e-07, 0.0),
    12: (0.0, -9.2824e-02, 3.7291e-02, -1.2834e-02, 3.1619e-03, -4.7023e-04, 4.0132e-05, -1.8298e-06, 3.5128e-08, 0.0),
    13: (-6.351, 8.3298e-04, 2.3041e-03, -3.555e-03, 1.1497e-03, -2.0087e-04, 2.1242e-05, -1.3374e-06, 4.5862e-08, -6.5798e-10),
    14: (-85.06, 7.0264e-02, -2.7256e-02, 5.4115e-03, -6.8511e-04, 5.756e-05, -3.1621e-06, 1.0641e-07, -1.906e-09, 1.2794e-11),
    15: (0.19375, -5.6665e-02, 4.4799e-03, 9.5979e-04, -2.3504e-04, 2.2461e-05, -1.1766e-06, 3.5257e-08, -5.6489e-10, 3.7298e-12),
    16: (-0.97618, -7.0223e-02, 1.4451e-02, -2.332e-03, 2.6535e-04, -2.037e-05, 1.0126e-06, -3.0859e-08, 5.2097e-10, -3.7196e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125978B2/embodiment-2")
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
