"""US11668907B2/embodiment-5: miniature camera lens, 6 elements, 7.23 mm, f/2.48. Optiland 0.7.1.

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
    (INF, -0.745, None),  # 1: stop
    (1.661, 1.169, (1.548, 45.8)),
    (152.399, 0.049, None),
    (9.051, 0.235, (1.679, 18.4)),
    (2.975, 0.805, None),  # 5
    (88.598, 0.27, (1.534, 55.9)),
    (10.397, 0.057, None),
    (INF, 0.215, None),
    (-7.391, 0.285, (1.562, 44.6)),
    (7.936, 1.12, None),  # 10
    (-3.958, 0.584, (1.669, 19.5)),
    (-2.088, 0.045, None),
    (-1.856, 0.307, (1.544, 56)),
    (-4.304, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.537, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.36243, 5.3246e-03, 2.9776e-04, -9.1567e-03, 1.8706e-02, -1.4971e-02, 5.6829e-03, -9.0942e-04, 0.0, 0.0),
    3: (90.0, -3.9693e-01, 1.0944e+00, -1.4966e+00, 1.1658e+00, -5.2875e-01, 1.3041e-01, -1.3591e-02, 0.0, 0.0),
    4: (-8.6032, -3.889e-01, 1.2219e+00, -1.5923e+00, 9.7038e-01, -1.9231e-01, -5.407e-02, 2.1766e-02, 0.0, 0.0),
    5: (-0.43377, -2.3967e-02, 3.8253e-01, -3.2788e-01, -2.9629e-01, 5.9897e-01, -2.4256e-01, 0.0, 0.0, 0.0),
    6: (-90.0, 1.5346e-01, -2.1959e-01, 3.3621e-01, -1.1203e+00, 1.788e+00, -1.1915e+00, 0.0, 0.0, 0.0),
    7: (63.028, 4.0254e-02, -2.0883e-01, -6.1396e-01, 9.4014e-01, -4.9741e-01, 0.0, 0.0, 0.0, 0.0),
    9: (-24.599, -2.1809e-01, 3.8791e-01, -5.3825e+00, 2.5003e+01, -7.0154e+01, 1.1384e+02, -9.4508e+01, 3.0002e+01, 0.0),
    10: (22.025, -1.0096e-02, -2.2563e-01, 1.3386e+00, -6.1121e+00, 1.8408e+01, -3.3163e+01, 3.5236e+01, -2.0356e+01, 4.8759e+00),
    11: (-0.60796, -3.8993e-02, 2.9863e-01, -6.7148e-01, 8.7778e-01, -7.1932e-01, 3.723e-01, -1.175e-01, 2.0564e-02, -1.5259e-03),
    12: (-0.012111, 3.5509e-02, -2.895e-02, 2.4402e-02, -6.6095e-03, -4.6214e-04, 7.1529e-04, -1.138e-04, 0.0, 0.0),
    13: (-0.045093, 2.1651e-01, -7.9189e-01, 1.5032e+00, -1.5947e+00, 1.0483e+00, -4.3411e-01, 1.1003e-01, -1.5563e-02, 9.3993e-04),
    14: (0.12383, 6.8006e-02, -3.8294e-01, 6.7775e-01, -6.3404e-01, 3.5875e-01, -1.2714e-01, 2.7636e-02, -3.3724e-03, 1.7688e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668907B2/embodiment-5")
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
