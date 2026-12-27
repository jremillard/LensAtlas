"""US12693502B2/embodiment-8: miniature camera lens, 8 elements, 5.39 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 5.39 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.2871, 1.657, (1.673, 32.2)),  # 1
    (3.6762, 2.762, None),
    (6.7033, 2.085, (1.72, 50.4)),
    (-22.0256, 0.517, None),
    (INF, 0.01, None),  # 5
    (7.4085, 0.549, (1.544, 56)),
    (7.4971, 0.386, None),
    (INF, 0.377, None),  # 8: stop
    (-10.8995, 0.265, (1.639, 23.5)),
    (35.1206, 0.244, None),  # 10
    (INF, -0.18, None),
    (5.2814, 1.139, (1.544, 56)),
    (-7.0675, 0.498, None),
    (22.0473, 0.4, (1.639, 23.5)),
    (8.9049, 0.485, None),  # 15
    (3.8699, 0.95, (1.544, 56)),
    (13.4424, 1.591, None),
    (-21.7391, 0.4, (1.66, 20.4)),
    (3.9711, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.247, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    6: (3.01097, -1.2235981e-02, 3.8384272e-03, -5.6238145e-03, 5.8501269e-03, -3.595143e-03, 1.3380112e-03, -2.6636891e-04, 1.2651927e-05, 4.5612712e-06, -6.1388182e-07, 0.0, 0.0, 0.0),
    7: (-7.44146, -1.5430425e-02, 4.2920832e-05, -6.2831028e-05, 8.0138451e-04, -6.9200471e-04, 6.7122636e-04, -5.6080946e-04, 2.735649e-04, -6.9200949e-05, 7.1229001e-06, 0.0, 0.0, 0.0),
    9: (9.12857, -2.7566489e-02, -9.4903502e-05, -3.8324401e-02, 1.2370032e-01, -2.1711595e-01, 2.4576825e-01, -1.8171482e-01, 8.4228282e-02, -2.2130804e-02, 2.5087468e-03, 0.0, 0.0, 0.0),
    10: (99.0, -2.094665e-02, -3.0128721e-02, 3.7825002e-02, -2.4120589e-02, 1.0343827e-02, -3.8112429e-03, 1.326982e-03, -3.3443406e-04, 3.9395694e-05, -4.0085267e-07, 0.0, 0.0, 0.0),
    12: (-22.088, 1.5609191e-02, -2.9708183e-02, 3.4556389e-02, -2.46821e-02, 1.188095e-02, -3.9379572e-03, 8.8317659e-04, -1.2756983e-04, 1.0690509e-05, -3.9463785e-07, 0.0, 0.0, 0.0),
    13: (2.34374, -1.5421359e-02, 3.5687464e-04, 1.444194e-03, -2.0964696e-03, 1.6311668e-03, -6.6585504e-04, 1.5006859e-04, -1.8626134e-05, 1.1510608e-06, -2.4327181e-08, 0.0, 0.0, 0.0),
    14: (11.7035, -4.6193414e-02, 2.1279104e-02, -2.5021382e-02, 2.401851e-02, -1.6943856e-02, 8.5965298e-03, -3.0112376e-03, 7.0804972e-04, -1.087552e-04, 1.038124e-05, -5.5308964e-07, 1.2385309e-08, 0.0),
    15: (2.75926, -5.1727531e-02, 2.9221099e-02, -2.3787791e-02, 1.6870045e-02, -9.1101296e-03, 3.6509725e-03, -1.0457365e-03, 2.0737639e-04, -2.7593278e-05, 2.3430802e-06, -1.1451209e-07, 2.4467656e-09, 0.0),
    16: (-0.326015, -2.8349102e-02, 1.2174763e-02, -7.1747901e-03, 3.5839117e-03, -1.3694503e-03, 3.8176193e-04, -7.6611381e-05, 1.0995109e-05, -1.1145716e-06, 7.7660277e-08, -3.5251797e-09, 9.3505052e-11, -1.0958706e-12),
    17: (1.71942, -5.3862531e-03, 1.6752151e-03, -1.1317149e-03, 5.20647e-04, -1.6780584e-04, 3.7302538e-05, -5.9397383e-06, 7.2223832e-07, -7.1126159e-08, 5.6298841e-09, -3.2471338e-10, 1.1531121e-11, -1.8304379e-13),
    18: (-99.0, -7.7881235e-02, 2.5178695e-02, -5.901164e-03, 2.0930137e-04, 4.6825091e-04, -2.0080341e-04, 4.6142211e-05, -6.9036564e-06, 7.0307101e-07, -4.8579691e-08, 2.186404e-09, -5.7926792e-11, 6.8597288e-13),
    19: (-0.687373, -7.3025684e-02, 2.5941935e-02, -7.6331979e-03, 1.6420114e-03, -2.5394063e-04, 2.8047841e-05, -2.1728418e-06, 1.1331873e-07, -3.5970225e-09, 4.6594289e-11, 9.0400536e-13, -4.1456807e-14, 4.4275261e-16),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693502B2/embodiment-8")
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
