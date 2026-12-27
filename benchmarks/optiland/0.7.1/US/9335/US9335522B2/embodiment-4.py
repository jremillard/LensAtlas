"""US9335522B2/embodiment-4: miniature camera lens, 6 elements, 3.71 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.71 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.57, 0.305, (1.535, 55.7)),  # 1
    (3.323, 0.06, None),
    (INF, 0.04, None),  # 3: stop
    (2.496, 0.441, (1.535, 55.7)),
    (4.067, 0.323, None),  # 5
    (11.99, 0.984, (1.535, 55.7)),
    (-2.187, 0.474, None),
    (-0.767, 0.433, (1.65, 21.4)),
    (-1.73, 0.052, None),
    (2.114, 1.0, (1.53, 55.8)),  # 10
    (-21.5, 0.087, None),
    (0.977, 0.433, (1.53, 55.8)),
    (0.833, 0.9, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.402, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.73483, -1.8365e-02, 2.3522e-02, 9.3874e-03, -2.3018e-02, -4.4324e-03, 0.0, 0.0),
    2: (-62.151, -3.9384e-02, 1.9536e-02, -2.2722e-02, -2.745e-02, 3.0328e-06, 0.0, 0.0),
    4: (-22.051, -9.5238e-02, 1.2462e-02, -2.9097e-02, -2.4403e-02, 2.8231e-09, 0.0, 0.0),
    5: (-16.903, -8.0119e-02, 5.9033e-03, -2.8684e-02, 4.1149e-02, -1.158e-02, 0.0, 0.0),
    6: (73.738, -4.8232e-02, -3.6564e-02, 6.7237e-02, -1.0805e-01, 8.0225e-02, -1.9426e-02, 0.0),
    7: (1.0974, -1.184e-02, -4.039e-02, 4.0044e-02, -2.3196e-02, -2.4414e-04, 3.5273e-03, -4.9937e-05),
    8: (-1.1355, 1.9355e-01, -2.9404e-01, 2.941e-01, -2.0334e-01, 7.8744e-02, -1.184e-02, 4.23e-05),
    9: (-1.0963, -8.1817e-03, 1.1864e-02, -1.2847e-02, 7.7092e-03, -2.0985e-03, 2.3793e-04, 0.0),
    10: (-8.6776, 3.7464e-02, -1.2502e-02, 4.2837e-04, 1.3011e-04, -1.7299e-05, 1.9795e-07, 0.0),
    11: (-19.587, 1.0376e-01, -3.539e-02, 4.7116e-03, -1.5563e-04, -2.1756e-05, 1.5309e-06, 0.0),
    12: (-2.7087, -1.0562e-02, -1.6883e-02, 2.9386e-03, 2.0213e-04, -9.0368e-05, 8.164e-06, -2.6552e-07),
    13: (-2.5192, -1.5794e-02, -1.2625e-02, 4.4585e-03, -6.9063e-04, 5.8296e-05, -2.5878e-06, 4.5321e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335522B2/embodiment-4")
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
