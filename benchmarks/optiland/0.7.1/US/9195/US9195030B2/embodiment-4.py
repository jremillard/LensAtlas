"""US9195030B2/embodiment-4: miniature camera lens, 6 elements, 4.25 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.25 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.313, None),  # 1: stop
    (1.553, 0.369, (1.544, 55.9)),
    (1.867, 0.214, None),
    (1.848, 0.356, (1.544, 55.9)),
    (3.711, 0.142, None),  # 5
    (48.685, 0.333, (1.544, 55.9)),
    (-2.878, 0.12, None),
    (-1.416, 0.854, (1.64, 23.3)),
    (-4.154, 0.118, None),
    (2.014, 0.5, (1.544, 55.9)),  # 10
    (5.365, 0.819, None),
    (14.248, 0.415, (1.544, 55.9)),
    (1.987, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.298, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.61852, -3.0507e-02, -5.6718e-02, 2.766e-01, -5.9173e-01, 5.9845e-01, -2.4773e-01, 0.0),
    3: (1.1613, -1.3002e-01, 2.8639e-02, 3.7701e-02, -2.0435e-01, 2.3804e-01, -1.5941e-01, 0.0),
    4: (-6.6738, -4.1031e-02, -8.1545e-02, -1.7345e-01, 3.5222e-01, -4.604e-01, 2.0772e-01, 0.0),
    5: (-22.004, -7.6725e-02, -3.1549e-01, 3.4136e-01, -5.3762e-01, 6.2658e-01, -2.1043e-01, 0.0),
    6: (-2.1551, -9.9449e-02, -1.2999e-01, -2.5851e-01, 4.6967e-01, -4.8799e-02, -8.8108e-02, 0.0),
    7: (-8.9132, -5.353e-02, -1.1843e-01, -1.1594e-02, 3.3149e-01, -3.5174e-01, 1.2808e-01, 0.0),
    8: (-0.91185, 1.017e-01, -1.8128e-01, 3.7103e-01, -3.6408e-01, 2.0846e-01, -5.2941e-02, 0.0),
    9: (-0.70392, -1.0207e-01, 1.8863e-01, -1.5581e-01, 1.0079e-01, -3.6192e-02, 4.9862e-03, 0.0),
    10: (-14.292, 1.935e-02, -3.3744e-02, 1.936e-02, -5.5211e-03, 4.6265e-04, 8.292e-05, -1.4345e-05),
    11: (-4.7274, 3.3697e-02, -4.4985e-02, 2.4675e-02, -7.5916e-03, 1.2811e-03, -1.0694e-04, 3.1672e-06),
    12: (25.706, -1.9429e-01, 1.2202e-01, -5.4497e-02, 1.58e-02, -2.6461e-03, 2.3271e-04, -8.3812e-06),
    13: (-9.6203, -1.0101e-01, 5.4207e-02, -2.0944e-02, 5.1372e-03, -7.8056e-04, 6.6228e-05, -2.3514e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9195030B2/embodiment-4")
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
