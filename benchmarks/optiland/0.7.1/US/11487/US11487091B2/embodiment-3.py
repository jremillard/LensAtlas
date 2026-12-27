"""US11487091B2/embodiment-3: miniature camera lens, 7 elements, 5.31 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.31 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.459, None),  # 1: stop
    (2.599, 0.734, (1.545, 56.1)),
    (17.569, 0.03, None),
    (3.356, 0.3, (1.669, 19.5)),
    (2.323, 0.437, None),  # 5
    (INF, 0.179, None),
    (8.629, 0.325, (1.669, 19.5)),
    (4.86, 0.097, None),
    (5.722, 0.618, (1.544, 56)),
    (75.612, 0.513, None),  # 10
    (-6.594, 0.449, (1.566, 37.4)),
    (-14.769, 0.03, None),
    (1.627, 0.415, (1.544, 56)),
    (2.64, 0.773, None),
    (2.05, 0.435, (1.534, 55.9)),  # 15
    (1.299, 0.7, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.437, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.028885, -2.1511e-03, 2.3216e-03, -3.176e-03, 9.8102e-04, -6.194e-05, -5.0465e-05, 0.0),
    3: (89.377, -1.8868e-03, -1.9353e-02, 2.2047e-02, -1.2689e-02, 3.5008e-03, -4.0541e-04, 0.0),
    4: (-16.054, 3.3565e-02, -4.6869e-02, 3.971e-02, -1.7283e-02, 3.8158e-03, -3.0643e-04, 0.0),
    5: (-3.2905, 8.7825e-03, -6.2292e-03, 9.3386e-04, 5.3516e-03, -3.5454e-03, 7.0031e-04, 0.0),
    7: (-69.212, -8.1575e-03, -1.9567e-02, 1.3587e-02, -1.0579e-02, 3.1533e-03, -2.3799e-04, 0.0),
    8: (-11.539, -9.906e-03, -4.6041e-02, 4.7879e-02, -2.7427e-02, 7.7164e-03, -7.9657e-04, 0.0),
    9: (-90.0, 4.1914e-02, -9.479e-02, 7.3701e-02, -2.9076e-02, 5.9251e-03, -4.9173e-04, 0.0),
    10: (-44.537, -2.977e-03, -1.2035e-02, -8.7427e-03, 9.9197e-03, -3.1288e-03, 3.2986e-04, 0.0),
    11: (-2.6716, 7.5467e-02, -5.4801e-02, 3.4842e-02, -2.1724e-02, 7.9718e-03, -1.4695e-03, 1.0495e-04),
    12: (-32.689, -7.648e-02, 5.6026e-02, -2.114e-02, 1.5321e-03, 9.8123e-04, -2.3292e-04, 1.508e-05),
    13: (-4.9675, 3.9481e-02, -3.1589e-02, 2.8437e-03, 8.0368e-04, -2.5928e-04, 3.1976e-05, -1.4819e-06),
    14: (-0.9447, 6.7864e-02, -6.7762e-02, 2.2066e-02, -4.1799e-03, 4.719e-04, -2.9314e-05, 7.733e-07),
    15: (-6.2854, -1.6024e-01, 5.5384e-02, -1.168e-02, 1.5807e-03, -1.2983e-04, 5.8742e-06, -1.1247e-07),
    16: (-4.2759, -1.0493e-01, 3.6081e-02, -8.7661e-03, 1.3478e-03, -1.2243e-04, 5.9771e-06, -1.2028e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487091B2/embodiment-3")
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
