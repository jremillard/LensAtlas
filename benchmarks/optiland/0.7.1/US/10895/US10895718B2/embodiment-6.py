"""US10895718B2/embodiment-6: wide-angle lens, 7 elements, 4.32 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 4.32 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.377, 0.275, (1.545, 56.1)),  # 1
    (-4.502, 0.32, None),
    (INF, -0.29, None),
    (2.021, 0.54, (1.544, 56)),
    (4.013, 0.119, None),  # 5
    (INF, 0.396, None),  # 6: stop
    (106.412, 0.694, (1.545, 56.1)),
    (-2.916, -0.356, None),
    (INF, 0.409, None),
    (-200.0, 0.35, (1.671, 19.5)),  # 10
    (8.455, 0.612, None),
    (-4.019, 0.355, (1.671, 19.5)),
    (-7.417, 0.118, None),
    (-3.724, 0.982, (1.544, 56)),
    (-0.971, 0.117, None),  # 15
    (7.324, 0.615, (1.534, 55.9)),
    (0.975, 0.956, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.397, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-22.182, 4.8765e-02, -2.0157e-02, 1.4119e-02, -5.7073e-03, 1.2497e-03, -1.1065e-04, 0.0, 0.0, 0.0),
    2: (-27.732, 6.5109e-02, -2.431e-02, 2.0516e-02, -8.109e-03, 1.6022e-03, -3.6525e-05, 0.0, 0.0, 0.0),
    4: (0.23666, -5.3107e-02, 4.4455e-02, -5.9847e-02, 4.984e-02, -2.4533e-02, 4.5967e-03, 0.0, 0.0, 0.0),
    5: (-13.549, -2.0503e-02, 1.4141e-02, -1.8975e-02, 1.1262e-02, -7.4768e-03, 2.5457e-03, 0.0, 0.0, 0.0),
    7: (-90.0, -1.8853e-02, 3.0294e-03, -2.9859e-02, 3.1746e-02, -2.1831e-02, 5.3836e-03, 0.0, 0.0, 0.0),
    8: (-31.633, -2.0247e-01, 2.2836e-01, -2.6205e-01, 1.8976e-01, -8.6147e-02, 2.2039e-02, -2.5372e-03, 0.0, 0.0),
    10: (-90.0, -8.7179e-02, 3.9452e-02, -4.7058e-02, 2.4061e-02, -1.0554e-02, 4.8022e-03, -1.0855e-03, 0.0, 0.0),
    11: (-26.044, -4.5615e-02, 2.2585e-03, -1.6174e-04, -6.711e-03, 4.5771e-03, -1.4908e-03, 2.3099e-04, 0.0, 0.0),
    12: (3.5808, -3.523e-02, -2.089e-02, -1.0041e-02, 2.3984e-02, -1.7389e-02, 6.6001e-03, -1.1e-03, 5.4065e-05, 0.0),
    13: (-10.428, -4.9345e-02, 2.2164e-03, -2.2516e-02, 2.8574e-02, -1.8073e-02, 6.7498e-03, -1.4559e-03, 1.6933e-04, -8.396e-06),
    14: (-0.37586, -5.2684e-02, 3.196e-02, -2.877e-02, 2.6568e-02, -1.3428e-02, 3.7143e-03, -5.6844e-04, 4.5173e-05, -1.4531e-06),
    15: (-3.8176, -1.2779e-01, 9.058e-02, -5.929e-02, 2.8463e-02, -8.0249e-03, 1.3184e-03, -1.2514e-04, 6.367e-06, -1.3438e-07),
    16: (-10.3, -4.3306e-02, 1.1659e-02, -3.0651e-03, 6.253e-04, -8.1531e-05, 6.5599e-06, -3.1687e-07, 8.4462e-09, -9.5658e-11),
    17: (-4.9277, -2.6363e-02, 6.8374e-03, -1.48e-03, 2.3026e-04, -2.4912e-05, 1.7881e-06, -8.0095e-08, 2.0102e-09, -2.1457e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895718B2/embodiment-6")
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
