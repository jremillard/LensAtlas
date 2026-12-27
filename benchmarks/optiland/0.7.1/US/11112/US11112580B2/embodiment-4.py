"""US11112580B2/embodiment-4: miniature camera lens, 8 elements, 6.77 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.77 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.924, None),  # 1: stop
    (2.566, 1.166, (1.545, 56.1)),
    (13.033, 0.057, None),
    (12.834, 0.3, (1.686, 18.4)),
    (5.77, 0.382, None),  # 5
    (INF, 0.123, None),
    (19.077, 0.32, (1.686, 18.4)),
    (15.726, -0.005, None),
    (INF, 0.106, None),
    (-21.605, 0.491, (1.544, 56)),  # 10
    (-16.563, -0.152, None),
    (INF, 0.257, None),
    (19.016, 0.43, (1.544, 56)),
    (43.498, 0.564, None),
    (9.638, 0.44, (1.566, 37.4)),  # 15
    (6.028, 0.293, None),
    (2.938, 0.568, (1.544, 56)),
    (6.326, 0.896, None),
    (-11.758, 0.646, (1.534, 55.9)),
    (4.15, 0.5, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.52225, 2.4131e-03, 4.6246e-03, -4.3458e-03, 2.7212e-03, -9.5217e-04, 1.7829e-04, -1.4348e-05, 0.0, 0.0),
    3: (-82.028, -1.3979e-02, 1.5929e-02, -6.1078e-03, 2.2296e-04, 5.4301e-04, -1.5312e-04, 1.2309e-05, 0.0, 0.0),
    4: (40.679, -2.3603e-02, 2.5007e-02, -1.2275e-02, 3.1805e-03, -2.7491e-04, -1.5772e-05, 2.7562e-06, 0.0, 0.0),
    5: (8.731, -1.1472e-02, 1.3236e-02, -8.7628e-03, 3.9272e-03, -1.0376e-03, 1.5496e-04, 0.0, 0.0, 0.0),
    7: (36.049, -3.066e-02, 1.0129e-03, -2.9842e-04, -1.0596e-03, 1.1155e-03, -2.8072e-04, 1.6309e-05, 0.0, 0.0),
    8: (29.0, -1.0066e-02, -4.2986e-02, 6.6479e-02, -6.4441e-02, 3.6303e-02, -1.1137e-02, 1.7414e-03, -1.0858e-04, 0.0),
    10: (33.276, 3.9439e-02, -9.9579e-02, 1.4611e-01, -1.3714e-01, 7.607e-02, -2.4089e-02, 4.0552e-03, -2.8232e-04, 0.0),
    11: (36.0, 5.3121e-02, -1.1178e-01, 1.0919e-01, -6.06e-02, 1.6231e-02, -2.3948e-04, -1.0062e-03, 2.3879e-04, -1.7995e-05),
    13: (-58.231, 3.9976e-02, -1.0231e-01, 8.3369e-02, -3.6958e-02, 6.915e-03, 6.2921e-04, -5.0812e-04, 8.2807e-05, -4.6804e-06),
    14: (70.959, 2.413e-03, -2.5678e-02, 1.0797e-02, 8.6148e-05, -2.0586e-03, 8.8541e-04, -1.6837e-04, 1.5269e-05, -5.3657e-07),
    15: (0.2511, -1.6966e-02, 4.2979e-03, -5.2864e-03, 2.4524e-03, -7.3081e-04, 1.472e-04, -1.9493e-05, 1.5261e-06, -5.2154e-08),
    16: (-99.0, -1.7617e-02, -5.5215e-04, 8.0386e-04, -4.9758e-04, 1.5321e-04, -2.3201e-05, 1.8169e-06, -7.0795e-08, 1.0853e-09),
    17: (-1.2331, -4.0733e-02, 8.2887e-03, -4.4793e-03, 1.4751e-03, -2.9456e-04, 3.5953e-05, -2.5697e-06, 9.8204e-08, -1.5477e-09),
    18: (-16.044, 1.4666e-02, -1.2815e-02, 3.2114e-03, -4.9936e-04, 4.8773e-05, -2.9651e-06, 1.1191e-07, -2.4685e-09, 2.4482e-11),
    19: (4.4442, -4.8623e-02, 9.6165e-03, -1.1311e-03, 1.0943e-04, -8.3371e-06, 4.417e-07, -1.4758e-08, 2.7757e-10, -2.2403e-12),
    20: (-0.45915, -5.1206e-02, 1.0506e-02, -1.7252e-03, 1.9325e-04, -1.3918e-05, 6.2125e-07, -1.6366e-08, 2.2995e-10, -1.3095e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 13, 6: 15, 7: 17, 8: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11112580B2/embodiment-4")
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
