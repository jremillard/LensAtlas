"""US10914919B2/embodiment-9: miniature camera lens, 7 elements, 5.76 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.76 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.999, None),  # 1: stop
    (1.732, 1.256, (1.518, 63.5)),
    (-6.768, 0.2, None),
    (-104.728, 0.16, (1.614, 26)),
    (2.673, 0.326, None),  # 5
    (-9.714, 0.315, (1.582, 30.2)),
    (-30.847, 0.336, None),
    (-19.415, 0.18, (1.639, 23.5)),
    (-5.661, 0.153, None),
    (-3.234, 0.203, (1.669, 19.5)),  # 10
    (-4.368, 0.885, None),
    (5.136, 0.19, (1.511, 56.8)),
    (1.933, 0.089, None),
    (3.983, 0.427, (1.669, 19.5)),
    (5.951, 0.2, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.673, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20746, -8.2364e-04, 5.1665e-03, -4.2423e-03, 2.0452e-03, -3.3624e-04, 0.0, 0.0),
    3: (-45.914, 8.0345e-03, 2.7901e-02, -3.3501e-02, 1.8529e-02, -5.2649e-03, 6.1203e-04, 0.0),
    4: (90.0, -1.37e-01, 3.6722e-01, -4.1742e-01, 2.5868e-01, -8.4844e-02, 1.1549e-02, 0.0),
    5: (-11.073, -1.2245e-01, 3.7536e-01, -3.3932e-01, 1.6509e-01, -2.3462e-02, 0.0, 0.0),
    6: (2.2891, -3.4585e-02, 1.2019e-01, -1.9708e-02, -3.5019e-02, 2.6237e-02, -1.4625e-03, 0.0),
    7: (-90.0, -9.8184e-03, 2.453e-02, 4.4244e-02, -7.6333e-02, 2.8412e-02, -5.7461e-04, 0.0),
    8: (45.884, -2.9792e-02, -2.9388e-01, 5.3268e-01, -7.0935e-01, 4.8042e-01, -1.3189e-01, 7.2341e-05),
    9: (19.482, 3.3285e-02, -1.4909e-01, 3.481e-01, -4.5788e-01, 2.8896e-01, -6.7195e-02, 9.2246e-06),
    10: (5.7152, -9.149e-02, 2.9311e-01, -2.8218e-01, 1.5473e-01, -7.275e-02, 2.147e-02, 0.0),
    11: (9.0187, -1.2016e-01, 2.308e-01, -2.5641e-01, 1.8314e-01, -8.4681e-02, 1.8956e-02, 0.0),
    12: (-50.0, -2.2512e-01, 1.041e-01, 7.9086e-03, -3.6112e-02, 1.6869e-02, -3.2125e-03, 2.25e-04),
    13: (-2.3093, -2.5697e-01, 1.6309e-01, -6.5277e-02, 1.2194e-02, -1.9562e-04, -2.582e-04, 2.6762e-05),
    14: (-13.626, -1.0498e-01, 9.504e-02, -6.243e-02, 2.5491e-02, -5.993e-03, 7.5543e-04, -3.9951e-05),
    15: (-21.553, -1.2316e-01, 1.0434e-01, -6.3984e-02, 2.4582e-02, -5.5156e-03, 6.7085e-04, -3.4433e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914919B2/embodiment-9")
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
