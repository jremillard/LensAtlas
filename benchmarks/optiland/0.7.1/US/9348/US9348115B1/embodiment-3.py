"""US9348115B1/embodiment-3: miniature camera lens, 5 elements, 1.28 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.28 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.331, 0.75, (1.723, 38)),  # 1
    (1.793, 1.529, None),
    (54.364, 2.678, (1.639, 23.5)),
    (-58.713, 0.02, None),
    (INF, 0.234, None),  # 5: stop
    (2.091, 1.02, (1.535, 55.7)),
    (-1.086, 0.333, None),
    (-0.727, 0.45, (1.639, 23.5)),
    (58.221, 0.137, None),
    (2.19, 1.308, (1.535, 55.7)),  # 10
    (-1.259, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.346, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-99.0, 1.0707e-02, -2.6203e-02, 1.534e-02, -6.9839e-03, 1.7455e-03, 0.0),
    4: (10.114, -1.6994e-01, 1.6934e-01, -1.7967e-01, 1.4466e-01, 1.3152e-04, -1.7135e-04),
    6: (-2.8691, -2.3801e-01, 1.6571e-01, -4.4708e-01, 2.7823e-01, 1.9438e-18, 8.2236e-05),
    7: (-0.63741, 1.4606e-02, 4.3584e-02, -1.2842e-01, 6.4993e-02, 1.9428e-18, 0.0),
    8: (-0.87595, 2.4428e-01, 8.0896e-03, 3.3224e-02, -1.9526e-02, 1.8809e-18, 3.1759e-03),
    9: (99.0, -3.3954e-02, 1.2094e-02, -3.6237e-04, -1.7578e-03, 3.505e-18, 0.0),
    10: (-5.7412, -7.5569e-02, 1.2814e-01, -1.29e-01, 7.4575e-02, -2.4451e-02, 8.9063e-04),
    11: (-4.6789, -1.264e-01, 1.6777e-01, -9.6639e-02, 3.4143e-02, -8.0794e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348115B1/embodiment-3")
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
