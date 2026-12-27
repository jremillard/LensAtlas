"""US9239447B1/embodiment-3: wide-angle lens, 6 elements, 3.03 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.03 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.088, None),  # 1: stop
    (1.848, 0.391, (1.544, 55.9)),
    (7.428, 0.221, None),
    (-14.489, 0.47, (1.544, 55.9)),
    (-2.171, 0.291, None),  # 5
    (-0.939, 0.22, (1.65, 21.5)),
    (-1.321, 0.05, None),
    (-1.583, 0.25, (1.65, 21.5)),
    (-2.743, 0.05, None),
    (3.8, 0.562, (1.544, 55.9)),  # 10
    (98.478, 0.05, None),
    (1.055, 0.572, (1.535, 55.7)),
    (0.994, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.267, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.51837, -4.9615e-02, -3.5021e-02, -2.5732e-01, 6.1875e-01, -1.1174e+00, 3.8876e-01, 6.446e-11),
    3: (74.377, -1.222e-01, -2.0567e-01, -5.5104e-03, -2.3219e-01, -7.3509e-02, 1.339e-01, 1.166e-09),
    4: (-73.515, -1.6209e-01, -1.6268e-01, -1.7165e-01, -2.1658e-01, 2.7932e-01, 9.3622e-02, -1.9379e-09),
    5: (2.4941, -1.4057e-01, -1.3161e-01, 9.9381e-02, -9.155e-02, 2.0787e-01, -1.2188e-01, -6.0509e-02),
    6: (-1.1529, -3.6734e-01, 1.1861e+00, -3.6565e+00, 8.5966e+00, -1.1505e+01, 7.7484e+00, -2.0293e+00),
    7: (-2.7527, 5.0239e-02, -2.1587e-01, 5.668e-01, -6.3316e-01, 3.1138e-01, -8.2249e-02, 2.5151e-02),
    8: (-16.507, 8.4661e-03, 3.3039e-02, -5.415e-02, 1.3013e-02, 5.4106e-04, -3.0549e-04, -1.6461e-03),
    9: (-34.968, -1.4758e-01, 1.6223e-01, -1.5046e-01, 1.2644e-01, -6.1084e-02, 1.1363e-02, 7.5347e-05),
    10: (-1.4396, 2.2742e-01, -4.3838e-01, 4.6676e-01, -3.5699e-01, 1.6968e-01, -4.4437e-02, 4.8103e-03),
    11: (-99.0, 2.3175e-01, -1.6887e-01, 4.929e-02, -3.2356e-03, -1.5908e-03, 3.5694e-04, -2.2214e-05),
    12: (-1.3755, -2.4282e-01, 5.215e-02, 1.3316e-02, -8.5351e-03, 1.6827e-03, -1.5155e-04, 5.2762e-06),
    13: (-1.5931, -2.1656e-01, 9.086e-02, -2.6708e-02, 5.1404e-03, -5.879e-04, 3.634e-05, -9.6072e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9239447B1/embodiment-3")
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
