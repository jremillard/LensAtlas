"""US9606325B2/embodiment-3: miniature camera lens, 5 elements, 5.08 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.08 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.553, 0.839, (1.544, 55.9)),  # 1
    (-7.873, 0.035, None),
    (INF, 0.035, None),  # 3: stop
    (5.571, 0.31, (1.65, 21.4)),
    (1.765, 0.3, None),  # 5
    (-8.277, 0.303, (1.544, 55.9)),
    (369.206, 0.805, None),
    (-7.257, 0.753, (1.65, 21.4)),
    (-4.363, 0.316, None),
    (4.155, 0.385, (1.544, 55.9)),  # 10
    (2.052, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.28838, 8.9569e-03, 8.1189e-03, -1.2786e-02, 1.4857e-02, -5.7151e-03, -4.9413e-07),
    2: (11.264, 8.8839e-02, -1.5658e-01, 2.313e-01, -1.7662e-01, 4.6514e-02, 0.0),
    4: (-38.314, 3.7159e-02, -1.5375e-01, 3.1005e-01, -2.501e-01, 5.3982e-02, 0.0),
    5: (-2.8771, 7.1919e-03, 9.8105e-02, -1.5419e-01, 5.1974e-01, -3.5229e-01, 0.0),
    6: (23.292, 7.4449e-02, -1.6791e-02, 4.7332e-02, 2.4351e-01, -2.206e-01, 0.0),
    7: (-72.365, 8.7165e-02, -2.0551e-03, 5.7558e-03, 1.2434e-01, -1.0606e-01, 0.0),
    8: (26.616, 4.3791e-04, -4.2937e-02, 1.075e-02, -2.0614e-03, 1.4755e-03, 0.0),
    9: (-4.8247, 6.9575e-03, -4.6976e-02, 2.7827e-02, -9.6692e-03, 1.5017e-03, 0.0),
    10: (-3.3435, -1.6008e-01, 2.6391e-02, 1.5389e-02, -8.4088e-03, 1.1477e-03, 0.0),
    11: (-0.60734, -2.1257e-01, 7.815e-02, -2.4218e-02, 5.3444e-03, -8.1693e-04, 5.4979e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606325B2/embodiment-3")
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
