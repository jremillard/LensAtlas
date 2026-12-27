"""US11668907B2/embodiment-2: miniature camera lens, 6 elements, 7.23 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.23 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.755, None),  # 1: stop
    (1.688, 1.2, (1.545, 56.1)),
    (14.002, 0.06, None),
    (5.076, 0.273, (1.669, 19.4)),
    (2.631, 0.756, None),  # 5
    (8.375, 0.3, (1.534, 55.9)),
    (6.68, 0.121, None),
    (INF, 0.286, None),
    (-2.479, 0.245, (1.544, 56)),
    (-188.042, 0.969, None),  # 10
    (40.816, 0.473, (1.669, 19.4)),
    (-6.168, 0.324, None),
    (-2.066, 0.563, (1.544, 56)),
    (-3.763, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.108, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.36809, 4.1177e-03, 8.0961e-04, -8.4223e-03, 1.8789e-02, -1.5081e-02, 5.5528e-03, -7.92e-04, 0.0, 0.0),
    3: (57.451, -3.9663e-01, 1.0948e+00, -1.4972e+00, 1.1658e+00, -5.2839e-01, 1.3043e-01, -1.3672e-02, 0.0, 0.0),
    4: (4.2934, -3.8291e-01, 1.2169e+00, -1.5909e+00, 9.7267e-01, -1.9514e-01, -5.407e-02, 2.1766e-02, 0.0, 0.0),
    5: (1.1493, -1.1492e-02, 3.8755e-01, -3.3563e-01, -2.818e-01, 5.9897e-01, -2.4256e-01, 0.0, 0.0, 0.0),
    6: (87.087, 1.7813e-01, -1.506e-01, 2.0615e-01, -9.5765e-01, 1.788e+00, -1.1915e+00, 0.0, 0.0, 0.0),
    7: (40.514, 1.0993e-01, -1.6691e-01, -5.3128e-01, 7.9247e-01, -4.9741e-01, 0.0, 0.0, 0.0, 0.0),
    9: (-4.7511, -2.5417e-01, 3.3942e-01, -5.1682e+00, 2.4789e+01, -7.0154e+01, 1.1384e+02, -9.4508e+01, 3.0002e+01, 0.0),
    10: (-90.0, -6.6225e-02, -2.0702e-01, 1.3269e+00, -6.0891e+00, 1.8423e+01, -3.3163e+01, 3.5236e+01, -2.0356e+01, 4.8759e+00),
    11: (-90.0, -1.4379e-02, 1.1856e-01, -2.3793e-01, 2.616e-01, -1.7934e-01, 7.8089e-02, -2.0904e-02, 3.1266e-03, -1.9942e-04),
    12: (4.4879, 2.062e-02, -2.0238e-02, 2.2454e-02, -1.6134e-02, 6.357e-03, -1.17e-03, 7.637e-05, 0.0, 0.0),
    13: (0.036692, 9.84e-02, -3.7441e-01, 6.6686e-01, -6.1936e-01, 3.4828e-01, -1.2221e-01, 2.6254e-02, -3.1687e-03, 1.6479e-04),
    14: (0.64455, -6.1751e-02, -1.5178e-01, 3.4436e-01, -3.0943e-01, 1.6147e-01, -5.291e-02, 1.0807e-02, -1.2625e-03, 6.4358e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668907B2/embodiment-2")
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
