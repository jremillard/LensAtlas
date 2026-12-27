"""US12669682B2/embodiment-6: camera lens, 6 elements, 12.66 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10000.0
STOP = 1
EPD = 12.66 / 1.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.507, None),  # 1: stop
    (4.115, 2.2, (1.626, 35.7)),
    (-17.1571, 0.05, None),
    (9.1105, 0.482, (1.697, 16.3)),
    (2.9066, 1.514, None),  # 5
    (-20.4382, 0.435, (1.639, 23.5)),
    (-12.5, -0.039, None),
    (INF, 0.348, None),
    (24.3967, 0.722, (1.669, 19.5)),
    (-34.0311, 0.289, None),  # 10
    (-2.0905, 0.35, (1.587, 28.3)),
    (-3.7074, 0.245, None),
    (3.6684, 0.804, (1.562, 44.6)),
    (5.5595, 4.76, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.629, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.0756516, -2.54310896e-05, 1.73699518e-04, -6.05278276e-05, 4.15267091e-06, 2.48890094e-06, -7.32107683e-07, 8.52026781e-08, -4.62859856e-09, 9.17484816e-11, 0.0, 0.0, 0.0),
    3: (-99.0, 1.46397604e-02, -9.95906682e-03, 4.41150421e-03, -1.25474707e-03, 2.29894111e-04, -2.70097374e-05, 1.9637883e-06, -8.04821541e-08, 1.42184157e-09, 0.0, 0.0, 0.0),
    4: (6.51225, -1.07045746e-02, 5.11510314e-04, -3.45259462e-03, 3.86760759e-03, -2.06644049e-03, 6.71801055e-04, -1.44174217e-04, 2.09812109e-05, -2.05832327e-06, 1.30759206e-07, -4.86787617e-09, 8.07501545e-11),
    5: (0.0380017, -3.18043822e-02, 8.70989211e-03, -5.85167545e-03, 3.47459735e-03, -1.39546106e-03, 3.44200646e-04, -4.70857663e-05, 2.08777981e-06, 3.13226962e-07, -4.7810464e-08, 1.960222e-09, 0.0),
    6: (25.9596, 6.54167765e-04, -3.96597122e-03, -2.06406923e-03, 5.11602469e-03, -4.30737313e-03, 2.10778258e-03, -6.52731525e-04, 1.30106706e-04, -1.6207272e-05, 1.1478625e-06, -3.52390631e-08, 0.0),
    7: (-99.0, -4.92866815e-03, -1.5446602e-02, 1.61090554e-02, -8.82449707e-03, 2.99209568e-03, -6.04269563e-04, 5.78458323e-05, 1.54878727e-06, -8.63820757e-07, 5.56811344e-08, 0.0, 0.0),
    9: (56.2421, -8.9158844e-03, -2.06700222e-02, 2.29007009e-02, -1.31920669e-02, 5.09100938e-03, -1.36359506e-03, 2.38855899e-04, -2.43980657e-05, 1.0912639e-06, 0.0, 0.0, 0.0),
    10: (-99.0, -6.57743218e-03, -2.48612651e-02, 1.87234426e-02, -5.24911642e-03, -3.91836641e-04, 9.07498907e-04, -3.8771306e-04, 9.24894599e-05, -1.31376185e-05, 1.03201442e-06, -3.44249562e-08, 0.0),
    11: (-1.32417, 6.26011539e-02, -6.27364268e-02, 6.69638134e-02, -4.71805277e-02, 2.27363392e-02, -7.73444813e-03, 1.87053485e-03, -3.1852071e-04, 3.7218632e-05, -2.83491284e-06, 1.26579841e-07, -2.5101204e-09),
    12: (-1.17282, -2.10272262e-02, 3.92484708e-02, -1.66651761e-02, 4.24972195e-03, -1.27516786e-03, 5.63586048e-04, -1.90536455e-04, 4.04980912e-05, -5.37564242e-06, 4.36909398e-07, -1.99901312e-08, 3.95734752e-10),
    13: (0.0748816, -1.05908653e-01, 6.37985345e-02, -3.68067523e-02, 1.64202229e-02, -5.46100729e-03, 1.33788889e-03, -2.38041019e-04, 3.01528449e-05, -2.63472287e-06, 1.5030901e-07, -5.02400268e-09, 7.44684358e-11),
    14: (0.747913, -3.8071841e-02, 9.48560813e-03, -2.83457232e-03, 7.90486885e-04, -2.01913968e-04, 4.49100703e-05, -7.9846415e-06, 1.04835014e-06, -9.53629013e-08, 5.5990101e-09, -1.88478063e-10, 2.72861196e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12669682B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
