"""US11402615B2/table-9: miniature camera lens, 7 elements, 5.486 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.486 / 1.43
HALF_FIELD = 39.485

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.775, None),  # 1: stop
    (2.433, 1.332, (1.5357, 74.64)),
    (7.421, 0.119, None),
    (4.347, 0.23, (1.661, 20.53)),
    (3.708, 0.595, None),  # 5
    (16.635, 0.245, (1.661, 20.53)),
    (7.117, 0.064, None),
    (13.555, 0.605, (1.5444, 55.82)),
    (452.716, 0.252, None),
    (3.534, 0.322, (1.6359, 23.82)),  # 10
    (2.908, 0.263, None),
    (2.62, 0.566, (1.5444, 55.82)),
    (-21.762, 0.614, None),
    (-4.156, 0.535, (1.5346, 55.69)),
    (4.015, 0.615, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.131, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.078656, -7.6921e-04, 5.8686e-04, -8.0113e-04, 4.1671e-04, -1.696e-04, 3.1811e-05, -2.8776e-06),
    3: (-18.382, -3.2565e-02, 1.6974e-02, -5.9668e-03, 1.4855e-03, -3.6285e-04, 7.5384e-05, -7.8596e-06),
    4: (4.254, -6.5865e-02, 3.1625e-02, -7.987e-03, 2.7444e-03, -1.2301e-03, 3.3108e-04, -2.6131e-05),
    5: (4.4475, -3.7514e-02, 6.1991e-03, 2.3423e-02, -2.8436e-02, 1.7227e-02, -5.5332e-03, 7.4793e-04),
    6: (98.734, -4.6437e-02, 2.6278e-02, -5.5806e-02, 5.0774e-02, -2.6506e-02, 7.1605e-03, -7.7096e-04),
    7: (-54.139, -4.1247e-02, 4.6736e-02, -7.3612e-02, 5.2529e-02, -2.1926e-02, 5.1439e-03, -5.049e-04),
    8: (-12.008, -4.9025e-02, 4.516e-02, -4.338e-02, 1.9443e-02, -4.0583e-03, 3.8137e-04, -9.3234e-06),
    9: (-87.159, -5.493e-02, 1.7604e-02, -1.1473e-02, 3.439e-03, 1.2744e-04, -2.8108e-04, 4.4339e-05),
    10: (-34.708, -1.9963e-02, -4.0221e-03, 1.4367e-02, -1.2162e-02, 4.0939e-03, -6.4164e-04, 3.933e-05),
    11: (-18.683, -7.6655e-02, 2.6424e-02, 5.827e-03, -9.3096e-03, 3.1306e-03, -4.4315e-04, 2.3177e-05),
    12: (-8.2726, 2.8241e-03, -5.3742e-02, 3.4449e-02, -1.1808e-02, 2.1328e-03, -1.9148e-04, 6.8389e-06),
    13: (39.315, 5.0542e-02, -6.3985e-02, 2.8713e-02, -7.2505e-03, 1.0303e-03, -7.54e-05, 2.2006e-06),
    14: (-0.56344, -8.6514e-02, 2.3694e-02, -1.9248e-03, -5.3743e-05, 1.8883e-05, -1.1531e-06, 2.3666e-08),
    15: (-24.774, -5.4534e-02, 1.7173e-02, -3.1502e-03, 3.3459e-04, -2.0992e-05, 7.2585e-07, -1.0561e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11402615B2/table-9")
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
