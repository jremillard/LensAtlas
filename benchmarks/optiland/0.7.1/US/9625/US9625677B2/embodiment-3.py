"""US9625677B2/embodiment-3: miniature camera lens, 5 elements, 3.052 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.052 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.20456, 0.470389, (1.565, 58)),  # 1
    (5.53062, 0.140163, None),
    (INF, 0.320944, None),  # 3: stop
    (14.2789, 0.45038, (1.565, 58)),
    (11.27537, 0.073618, None),  # 5
    (6.24398, 0.456628, (1.514, 56.8)),
    (5.43099, 0.116674, None),
    (-27.5977, 0.87878, (1.565, 54.5)),
    (-1.17466, 0.05, None),
    (10.04847, 0.936174, (1.607, 26.6)),  # 10
    (1.34848, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.247788, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.01823, 4.0757e-03, 4.69096e-02, -5.45436e-02, 2.82765e-02, 3.62851e-03, -6.42759e-03),
    2: (12.064498, 7.36094e-03, -3.5703e-02, 3.74589e-02, 9.54053e-03, -5.39304e-02, 2.3377e-02),
    4: (-31.528658, -7.1484e-02, 3.39407e-02, -1.20759e-01, 3.78945e-02, 2.79204e-02, -5.5969e-02),
    5: (20.647357, -1.30006e-01, -4.36069e-02, -1.918e-02, 6.37256e-03, -7.87619e-03, 3.44921e-03),
    6: (-50.0, -1.76196e-01, 1.85406e-02, -7.24543e-02, 9.41684e-03, 5.94468e-02, -2.40058e-02),
    7: (-50.0, -7.31653e-02, -1.88986e-02, 1.40468e-02, -1.83626e-03, -1.89102e-03, 7.72277e-05),
    8: (-50.0, -3.18537e-02, 1.53e-02, -6.45873e-03, -2.93333e-03, 6.9847e-04, 2.26555e-05),
    9: (-1.166205, 4.98008e-02, -1.88741e-02, 3.49672e-03, 5.76667e-04, -2.09686e-04, 2.08365e-05),
    10: (28.658652, -1.03763e-01, 4.82113e-02, -2.794e-02, 1.68728e-03, 2.96693e-03, -6.82747e-04),
    11: (-6.385857, -2.09274e-02, 1.96098e-03, -2.53652e-04, 2.82539e-05, -2.55444e-06, 4.67639e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625677B2/embodiment-3")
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
