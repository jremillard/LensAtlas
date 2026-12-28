"""US8520321B2/example-3: miniature camera lens, 4 elements, 3.657 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.657 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.84752, 0.8, (1.535, 56.3)),
    (-2.42745, 0.04, None),
    (-4.3553, 0.388, (1.614, 25.6)),
    (3.29994, 0.53, None),  # 5
    (-3.93086, 0.82, (1.535, 56.3)),
    (-1.06343, 0.206, None),
    (8.56568, 0.51, (1.535, 56.3)),
    (1.01004, 0.24, None),
    (INF, 0.1, (1.52, 64.2)),  # 10
    (INF, 0.869, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    2: (0.005609, 0.0, -2.7849e-02, 0.0, -5.0689e-02, 0.0, 2.8226e-02, 0.0, -7.7274e-02, 0.0, 2.393e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.54111, 0.0, -2.0683e-02, 0.0, 1.94e-04, 0.0, 2.8007e-02, 0.0, -6.7556e-02, 0.0, 6.471e-03, 0.0, 0.0, 0.0, 9.588e-03, 0.0, -9.119e-03),
    4: (-0.85431, 6.411e-03, -2.4307e-02, 3.414e-03, 2.3079e-02, 4.8185e-02, 7.2155e-02, -5.763e-02, -1.5334e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.252443, 8.936e-03, -1.2991e-02, 5.6166e-02, -2.4641e-02, -3.1944e-02, 4.9117e-02, 3.7717e-02, -2.3595e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (3.75366, 8.549e-03, 5.8853e-02, -7.4201e-02, 1.0338e-02, 8.411e-03, 3.24e-04, 7.54e-04, -1.0722e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.80011, -3.088e-03, -6.1287e-02, 8.7873e-02, -1.21231e-01, 6.8991e-02, -1.886e-03, 1.2512e-02, -9.196e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-10.0, -4.3975e-02, -1.6083e-01, 7.2926e-02, -1.1581e-02, 1.6032e-02, 4.46e-04, -5.081e-03, 1.12e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-6.04043, 1.8812e-02, -2.11968e-01, 1.66538e-01, -4.3507e-02, -1.1207e-02, 8.63e-03, -1.615e-03, 6.6e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8520321B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
