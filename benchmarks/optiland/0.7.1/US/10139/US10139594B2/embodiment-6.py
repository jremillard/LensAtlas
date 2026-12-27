"""US10139594B2/embodiment-6: miniature camera lens, 4 elements, 8.41 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.41 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.798, 1.089, (1.515, 56.5)),  # 1
    (-9.605, -0.28, None),
    (INF, 0.35, None),  # 3: stop
    (-9.195, 2.7, (1.607, 26.6)),
    (9.753, 1.182, None),  # 5
    (5.445, 0.466, (1.66, 20.4)),
    (5.102, 0.459, None),
    (-2.371, 0.43, (1.544, 55.9)),
    (-3.505, 0.958, None),
    (INF, 0.3, (1.51, 64.2)),  # 10
    (INF, 0.989, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.2681, 5.9041e-04, 3.0563e-03, -7.5902e-03, 5.8148e-03, -2.6458e-03, 5.5685e-04, -4.834e-05),
    2: (7.2575, -2.7686e-03, -2.8757e-03, 5.5663e-04, -1.2066e-03, 4.8806e-04, -6.5615e-05, 0.0),
    4: (15.714, 7.0079e-03, 2.8595e-04, 7.2772e-04, -1.2254e-03, 6.5938e-04, -9.0533e-05, 0.0),
    5: (26.822, 6.6675e-03, 3.353e-03, 1.1274e-03, -8.2818e-04, 4.0842e-04, 0.0, 0.0),
    6: (-2.6338, -5.5894e-02, 7.2415e-03, -7.6254e-03, 2.133e-03, -6.8344e-04, 1.5651e-04, 0.0),
    7: (4.2232, -7.1609e-02, 1.3664e-02, -6.147e-03, 1.2629e-03, -9.2164e-05, 4.6431e-06, 0.0),
    8: (-0.52139, -2.1907e-02, 2.9287e-02, -2.8888e-03, -1.8073e-03, 5.906e-04, -6.0488e-05, 1.7487e-06),
    9: (-0.31495, -7.9344e-03, 1.6792e-02, -4.0898e-03, 2.6185e-04, 6.549e-05, -2.0311e-05, 2.0687e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139594B2/embodiment-6")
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
