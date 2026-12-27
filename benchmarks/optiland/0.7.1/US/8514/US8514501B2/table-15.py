"""US8514501B2/table-15: miniature camera lens, 5 elements, 3.27 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.27 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.112, None),  # 1: stop
    (1.33012, 0.533, (1.535, 56.3)),
    (-3.4286, 0.068, None),
    (-1.9618, 0.24, (1.614, 25.6)),
    (-28.9687, 0.292, None),  # 5
    (22.4719, 0.24, (1.583, 30.2)),
    (8.1825, 0.281, None),
    (-1.74257, 0.59, (1.535, 56.3)),
    (-0.79646, 0.208, None),
    (7.8619, 0.415, (1.535, 56.3)),  # 10
    (0.95035, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.63822, 3.86548e-01, -7.32756e-01, 1.40021e+00, -2.26714e+00, 2.99136e-01, 1.89622e-01, 0.0),
    3: (-21.442, -5.82201e-02, -3.73868e-01, 1.71368e-01, -5.88116e-01, -2.4912e+00, 1.41639e+00, 0.0),
    4: (-9.13381, 8.25835e-02, -3.43371e-01, 7.35777e-01, -3.5906e+00, 5.14231e+00, -4.51671e+00, 0.0),
    5: (-30.0, 5.97502e-02, -3.01626e-01, 1.23716e+00, -3.40825e+00, 2.9154e+00, 0.0, 0.0),
    6: (-30.0, -7.34152e-01, 8.22841e-01, -4.79086e+00, 1.12293e+01, -9.84283e+00, -1.14527e+00, 0.0),
    7: (-2.74808, -4.88822e-01, 8.65238e-01, -3.33642e+00, 8.03414e+00, -9.83531e+00, 6.63131e+00, -2.04704e+00),
    8: (-11.6251, -2.59046e-01, 5.2326e-01, -1.19947e+00, 1.41969e+00, -5.13982e-01, -1.1281e-01, 0.0),
    9: (-3.67583, -3.74086e-01, 4.72975e-01, -5.72218e-01, 4.20335e-01, -1.04367e-01, -5.18055e-03, 0.0),
    10: (0.0, -3.4967e-01, 1.49778e-01, -1.24644e-02, -3.23584e-02, 2.47749e-02, 5.50505e-04, 0.0),
    11: (-6.01808, -2.20257e-01, 1.51627e-01, -8.56666e-02, 3.06676e-02, -6.25686e-03, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514501B2/table-15")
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
