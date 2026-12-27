"""US11099359B2/embodiment-5: miniature camera lens, 5 elements, 3.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4049, None),  # 1: stop
    (1.7003, 0.8397, (1.546, 54.11)),
    (13.066, 0.0883, None),
    (-26.8384, 0.212, (1.666, 20.37)),
    (11.483, 0.3509, None),  # 5
    (INF, 0.4247, (1.666, 20.37)),
    (INF, 0.3137, None),
    (-3.6917, 0.5841, (1.546, 54.11)),
    (-1.5626, 0.0301, None),
    (2384.6432, 0.4413, (1.666, 20.37)),  # 10
    (708.7463, 0.1762, None),
    (3.0576, 0.4, (1.546, 54.11)),
    (1.1107, 0.4946, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4244, None),  # 15
    (INF, -0.023844, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.9011, 6.8496e-03, 8.0169e-02, -2.7497e-01, 5.6108e-01, -7.0649e-01, 5.2906e-01, -2.1978e-01, 3.8375e-02, 0.0),
    3: (-0.6, -9.3996e-02, 7.9219e-02, -3.2237e-02, -6.35e-03, -8.455e-02, 1.5962e-01, -1.0159e-01, 2.2396e-02, 0.0),
    4: (-0.6, -1.2414e-01, 2.8243e-01, -1.959e-01, -3.8608e-02, 1.8038e-01, -1.0756e-01, 2.2317e-02, 0.0, 0.0),
    5: (-90.5221, -5.8344e-02, 9.8743e-02, 6.422e-01, -2.7613e+00, 5.497e+00, -6.0803e+00, 3.5998e+00, -8.8339e-01, 0.0),
    6: (21.8743, -1.7714e-01, 2.1254e-01, -9.5199e-01, 2.2604e+00, -3.029e+00, 2.1294e+00, -6.0792e-01, 0.0, 0.0),
    7: (-14.7928, -9.7907e-02, -7.1259e-02, 2.6374e-01, -5.9105e-01, 7.9911e-01, -6.0262e-01, 2.3838e-01, -3.8693e-02, 0.0),
    8: (0.4618, -3.47e-02, 6.476e-03, 2.1686e-01, -7.3334e-01, 1.0639e+00, -7.8781e-01, 2.9684e-01, -4.5707e-02, 0.0),
    9: (-0.9694, 8.4981e-02, -2.0134e-01, 1.9992e-01, -8.1448e-02, -1.9298e-02, 3.9092e-02, -1.6071e-02, 2.1773e-03, 0.0),
    10: (-6.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.0, 3.6606e-01, -6.672e-01, 6.0577e-01, -3.618e-01, 1.4566e-01, -3.8698e-02, 6.4527e-03, -6.0763e-04, 2.4502e-05),
    12: (-1.2105, -2.0594e-01, -5.8531e-02, 1.3239e-01, -6.9355e-02, 1.8954e-02, -3.0109e-03, 2.7597e-04, -1.3211e-05, 2.4218e-07),
    13: (-5.6365, -1.5818e-01, 6.1912e-02, -1.3961e-02, 3.5149e-03, -1.3444e-03, 3.7083e-04, -5.7423e-05, 4.601e-06, -1.4951e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-5")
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
