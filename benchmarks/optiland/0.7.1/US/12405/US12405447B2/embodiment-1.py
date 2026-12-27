"""US12405447B2/embodiment-1: wide-angle lens, 8 elements, 2.4 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.4 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.6574, 0.8, (1.804, 39.6)),  # 1
    (3.2467, 2.362, None),
    (-6.2966, 0.86, (1.544, 56)),
    (13.8696, 2.613, None),
    (INF, 0.032, None),  # 5: stop
    (10.8982, 1.293, (1.8, 42.2)),
    (-6.8576, 0.861, None),
    (14.4509, 0.977, (1.534, 55.9)),
    (-12.7359, 0.248, None),
    (INF, -0.086, None),  # 10
    (6.3573, 1.738, (1.729, 54.7)),
    (-5.7679, 0.005, (1.55, 43.9)),
    (-5.7679, 0.6, (1.923, 18.9)),
    (4.9211, 0.277, None),
    (5.2185, 1.179, (1.544, 56)),  # 15
    (-25.1738, 1.5, None),
    (INF, 0.7, (1.516, 64.1)),
    (INF, 0.832, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (1.09584, 1.8922923e-02, -2.8274171e-03, 3.7208899e-04, -3.5578309e-05, 2.0062293e-06, -4.4180722e-08, -3.0286529e-10),
    4: (20.0675, 2.5704233e-02, -8.5814373e-04, -4.0456143e-04, 3.5911982e-04, -9.4293697e-05, 1.2777705e-05, -7.5609813e-07),
    8: (-52.2907, 5.0344354e-03, 1.0079515e-03, -1.6094015e-04, 2.9165429e-05, 1.0441488e-05, -3.997053e-06, 4.0368928e-07),
    9: (11.5381, 3.244637e-03, 1.0641986e-03, 3.6014885e-04, -2.3568404e-04, 9.0199549e-05, -1.6376871e-05, 1.2399398e-06),
    15: (-1.55918, -9.6140022e-03, 6.9986538e-04, -2.6965316e-04, 1.5255773e-04, -5.0625508e-05, 8.9978888e-06, -5.5763402e-07),
    16: (59.6361, -3.3558075e-03, -1.0622954e-03, 6.8942782e-04, -2.4867892e-04, 5.4110134e-05, -6.4269507e-06, 3.5576392e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12405447B2/embodiment-1")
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
