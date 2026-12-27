"""US9507126B2/embodiment-7: miniature camera lens, 6 elements, 4 mm, f/1.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4 / 1.71

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.452, 0.537, (1.544, 55.9)),  # 1
    (7.734, 0.188, None),
    (INF, -0.138, None),  # 3: stop
    (1.754, 0.2, (1.65, 21.4)),
    (1.26, 0.268, None),  # 5
    (3.852, 0.867, (1.555, 47.5)),
    (-3.601, 0.461, None),
    (-1.2, 0.295, (1.65, 21.4)),
    (-2.008, 0.03, None),
    (2.239, 0.593, (1.634, 23.8)),  # 10
    (4.434, 0.575, None),
    (3.401, 0.584, (1.634, 23.8)),
    (1.845, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.207, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.078, 1.437e-02, -2.9104e-02, 2.7003e-02, -1.8844e-02, 6.4442e-03, -9.0366e-04, 0.0),
    2: (20.038, 6.7037e-02, -1.0926e-01, 8.3041e-02, -3.8652e-02, 9.2744e-03, -9.7086e-04, 0.0),
    4: (-13.555, 1.3203e-01, -3.4814e-01, 3.328e-01, -1.7877e-01, 5.1405e-02, -6.8829e-03, 0.0),
    5: (-7.1014, 1.4971e-01, -3.4678e-01, 3.5053e-01, -2.0411e-01, 6.5817e-02, -9.0148e-03, 0.0),
    6: (-90.0, 1.2574e-01, -2.1687e-01, 2.0372e-01, -1.3455e-01, 4.8501e-02, -6.5029e-03, 0.0),
    7: (-32.121, -1.3609e-01, 9.7155e-02, -1.1792e-01, 9.4508e-02, -4.656e-02, 1.2717e-02, -1.5192e-03),
    8: (-0.91421, 1.5482e-01, -2.1539e-01, 1.8168e-01, -8.6497e-02, 2.0693e-02, -1.8289e-03, 0.0),
    9: (-9.3338, -1.1284e-01, 2.5685e-02, 2.832e-04, 1.1809e-03, -3.0383e-03, 8.4999e-04, 0.0),
    10: (-4.4845, -6.2616e-02, 4.1581e-02, -5.4782e-02, 2.9312e-02, -9.8357e-03, 1.3817e-03, 0.0),
    11: (-37.048, 8.5093e-02, -6.3026e-02, 1.8953e-02, -2.6372e-03, 8.6619e-05, 1.0055e-05, 0.0),
    12: (0.39434, -1.5719e-01, 3.6965e-02, 1.333e-03, -2.0212e-03, 3.601e-04, -3.6491e-05, 2.2746e-06),
    13: (-0.53243, -1.6989e-01, 5.9004e-02, -1.7816e-02, 3.6653e-03, -4.8759e-04, 3.7404e-05, -1.3372e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507126B2/embodiment-7")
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
