"""US11402611B2/table-19: miniature camera lens, 5 elements, 3.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.7 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2222, None),  # 1: stop
    (1.6348, 0.4529, (1.54, 56.1)),
    (2.1318, 0.2884, None),
    (2.4424, 0.6727, (1.54, 56.1)),
    (-9.084, 0.03, None),  # 5
    (4.8178, 0.2643, (1.66, 20.4)),
    (2.4204, 0.5808, None),
    (-334.3239, 0.7393, (1.64, 23.5)),
    (9.5878, 0.03, None),
    (1.3081, 0.4565, (1.54, 56.1)),  # 10
    (1.1906, 0.4743, None),
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.3884, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-8.6908, 2.0417e-01, -2.8615e-01, 3.0181e-01, -2.803e-01, 1.6974e-01, -7.7751e-02, 2.2056e-02, 0.0, 0.0),
    3: (-11.9613, 7.4393e-02, -2.098e-01, 1.3787e-01, -9.0528e-02, 4.051e-03, 5.4618e-02, -2.1166e-02, 0.0, 0.0),
    4: (-13.4279, 5.6547e-02, -1.5774e-01, 1.2312e-01, -1.7358e-01, 9.2043e-02, 9.6567e-02, -6.5875e-02, 0.0, 0.0),
    5: (-87.6338, -9.5745e-02, 1.395e-01, -3.6205e-01, 3.5479e-01, -9.151e-02, -3.1785e-02, 1.2314e-02, 0.0, 0.0),
    6: (16.052, -1.0274e-01, 2.7135e-01, -6.7818e-01, 1.0409e+00, -1.0338e+00, 6.1491e-01, -1.74e-01, 0.0, 0.0),
    7: (-12.8529, 9.1242e-02, -5.4053e-02, 1.5367e-01, -3.1256e-01, 3.4714e-01, -2.0341e-01, 4.7063e-02, 0.0, 0.0),
    8: (13.3405, 7.638e-02, -2.8122e-01, 5.5266e-01, -1.119e+00, 1.7618e+00, -1.9347e+00, 1.3454e+00, -5.303e-01, 8.9529e-02),
    9: (-99.0, -1.2244e-01, 2.3567e-01, -3.6808e-01, 3.5119e-01, -2.158e-01, 8.4823e-02, -2.051e-02, 2.7589e-03, -1.5638e-04),
    10: (-7.039, -1.8655e-01, 4.3349e-02, -2.9365e-02, 3.665e-02, -1.9139e-02, 5.1589e-03, -7.753e-04, 6.22e-05, -2.0896e-06),
    11: (-2.0554, -2.4216e-01, 1.2785e-01, -5.1875e-02, 1.4504e-02, -2.5763e-03, 3.1009e-04, -3.0922e-05, 2.5568e-06, -1.0741e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11402611B2/table-19")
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
