"""US11493737B2/embodiment-4: miniature camera lens, 7 elements, 6.342 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.342 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.060806348, 0.464, (2.001, 29.13)),  # 1
    (-32.69610345, 0.042, None),
    (INF, 0.013, None),  # 3: stop
    (-48.41379813, 0.302, (1.607, 26.6)),
    (5.502597319, 0.614, None),  # 5
    (23.55198437, 1.87, (1.565, 58)),
    (-5.120686895, 0.05, None),
    (-43.90396444, 0.733, (1.661, 20.4)),
    (20.01626531, 0.768, None),
    (-5.250110051, 1.614, (1.565, 58)),  # 10
    (-4.99927293, 0.05, None),
    (-4.090879102, 1.426, (1.565, 58)),
    (-2.643227385, 0.05, None),
    (3.544063947, 1.502, (1.661, 20.4)),
    (2.120957399, 1.8, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.6632346, -8.751125e-04, 3.326652e-04, -1.385626e-04, 1.135853e-05),
    2: (46.08319, 1.13103e-02, -2.443774e-03, 2.77998e-04, -9.213627e-06),
    4: (50.0, 1.558936e-02, -4.720184e-03, 8.290451e-04, -4.940385e-05),
    5: (-1.069464, -4.672758e-03, 7.261899e-05, 2.817648e-05, -1.989951e-06),
    6: (15.982, -1.418853e-03, -3.443427e-04, 1.149256e-05, -1.138589e-05),
    7: (1.735827, -2.904622e-03, 8.879534e-06, 1.195794e-05, -1.82128e-06),
    8: (-50.0, -9.060118e-03, -6.059265e-04, -6.913598e-06, 6.04472e-06),
    9: (-17.2697, -2.7664e-03, -5.724507e-04, 4.245697e-05, -3.393583e-07),
    10: (-0.9324283, 1.217035e-04, -6.331365e-04, 8.659758e-05, -2.481574e-06),
    11: (-0.4477778, -1.565971e-03, -2.035113e-04, 1.478901e-05, -5.429445e-08),
    12: (-0.7095487, 6.176266e-03, -1.819286e-04, 2.691317e-06, -8.142693e-07),
    13: (-0.9586706, 5.859864e-03, -2.198466e-05, -6.759165e-06, -1.722853e-07),
    14: (-4.489939, -2.389821e-03, -8.691246e-05, 5.084918e-06, -1.110144e-07),
    15: (-3.168316, -2.720577e-03, 6.75915e-05, -8.812636e-07, 1.181828e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11493737B2/embodiment-4")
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
