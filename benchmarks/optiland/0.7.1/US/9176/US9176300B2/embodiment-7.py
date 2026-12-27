"""US9176300B2/embodiment-7: wide-angle lens, 6 elements, 2.05 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.05 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.58, 1.759, (1.535, 55.7)),  # 1
    (1.608, 1.941, None),
    (-4.242, 2.001, (1.544, 55.9)),
    (-2.63, 0.05, None),
    (INF, 0.309, None),  # 5: stop
    (4.729, 1.387, (1.497, 81.3)),
    (-2.886, 0.812, None),
    (89.9, 0.5, (1.839, 23.9)),
    (2.857, 2.0, (1.497, 81.3)),
    (50.73, 0.34, None),  # 10
    (2.275, 0.4, (1.535, 55.7)),
    (5.28, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2, None),
    (INF, 0.4, (1.517, 64.2)),  # 15
    (INF, 0.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-21.826, -5.5431e-04, 1.25e-04, -5.6679e-06, 1.1749e-07, 0.0, 0.0),
    2: (-1.0712, 1.1645e-02, 2.0705e-03, 1.0359e-03, -2.3032e-04, 0.0, 0.0),
    3: (3.4914, -1.5523e-02, -2.9505e-03, 2.279e-03, -3.7717e-05, 0.0, 0.0),
    4: (-4.125, -1.3489e-02, 6.2242e-03, -1.7722e-03, 8.3496e-04, 0.0, 0.0),
    6: (2.3988, 4.6076e-03, -2.8625e-03, 7.0915e-04, -1.3561e-04, 0.0, 0.0),
    7: (0.78171, -9.5407e-03, 5.5956e-03, -3.8724e-04, 4.5411e-05, 0.0, 0.0),
    8: (-1.0, -2.5e-02, 4.1037e-03, -9.7732e-04, 7.8961e-05, 2.6745e-04, -1.7561e-05),
    10: (-90.0, -5.9188e-02, 1.2111e-02, -1.2659e-03, 6.0861e-05, 0.0, 0.0),
    11: (-8.9183, 1.131e-01, -6.284e-02, 1.4194e-02, -2.1945e-03, 8.867e-05, -1.8619e-06),
    12: (2.6442, 1.3173e-01, -7.2296e-02, 1.5554e-02, -1.7005e-03, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176300B2/embodiment-7")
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
