"""US10459202B2/embodiment-1: miniature camera lens, 7 elements, 3.907 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.907 / 2.3
HALF_FIELD = 37.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (2.614, 0.18, (1.7521, 25.05)),
    (1.746, 0.05, None),
    (2.309, 0.426, (1.5441, 56.12)),
    (120.997, 0.03, None),  # 5
    (1.903, 0.304, (1.7225, 29.23)),
    (2.018, 0.542, None),
    (11.887, 0.366, (1.6713, 19.24)),
    (4.858, 0.351, None),
    (-10.807, 1.049, (1.5352, 56.12)),  # 10
    (-1.23, 0.02, None),
    (7.808, 0.554, (1.5352, 56.12)),
    (5.316, 0.1, None),
    (4.51, 0.634, (1.5352, 56.12)),
    (1.244, 0.976, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.196, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.3731, -3.2429e-02, -5.828e-03, -8.9983e-03, 1.6874e-02, 4.9488e-03, -8.1299e-03, -6.4832e-03),
    3: (-2.1882, -2.4314e-02, 2.746e-03, 1.3807e-02, 8.3937e-03, 1.7472e-02, 1.2216e-02, 4.6526e-02),
    4: (-4.0909, -3.3051e-02, 1.0867e-02, 1.7942e-02, 6.3424e-04, 7.8632e-03, 1.4327e-02, 7.5626e-02),
    5: (0.0, -3.6048e-02, 1.8658e-03, -1.5929e-02, 2.0551e-03, -3.1704e-03, 5.3907e-04, -2.6354e-02),
    6: (0.0, 3.8133e-02, 6.9601e-03, 1.3756e-02, -4.3439e-03, -8.0138e-03, -8.0564e-05, -8.5628e-04),
    7: (0.0, 3.7502e-02, 1.0895e-02, 1.9477e-02, 5.1241e-02, -3.073e-02, -5.3702e-02, 3.7794e-02),
    8: (37.862, -1.1721e-01, -1.0036e-02, 3.3774e-03, 1.7743e-02, -3.0484e-04, -6.9591e-03, 8.0525e-03),
    9: (8.9913, -8.113e-02, 3.0246e-03, 1.1634e-03, -7.1549e-04, 4.2424e-04, 0.0, 0.0),
    10: (-207.71, 1.1626e-02, 1.4827e-02, -7.5739e-03, 2.0498e-04, 5.9046e-04, 1.1214e-05, -2.7251e-05),
    11: (-2.9666, -5.9634e-02, 1.8428e-02, -1.4667e-03, 5.7788e-04, 2.4487e-05, 1.1735e-05, 5.4298e-06),
    12: (9.3498, -3.2862e-02, 2.0469e-03, 1.323e-04, -3.4172e-06, 7.9234e-06, 1.0213e-06, -3.1332e-07),
    13: (-0.59666, -2.923e-03, 2.4904e-04, 2.4318e-05, -3.5974e-06, -2.7228e-08, -4.9626e-08, -4.0272e-09),
    14: (-9.4616, 4.6556e-04, 2.6222e-04, 2.2014e-05, 4.0914e-06, 1.2858e-07, -2.6333e-08, -9.3724e-09),
    15: (-4.3062, -1.5011e-02, 2.1326e-03, -1.9416e-04, 1.06e-05, 2.011e-07, 2.4334e-09, -2.0673e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10459202B2/embodiment-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
