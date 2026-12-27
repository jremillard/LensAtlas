"""US12436368B2/table-11: miniature camera lens, 7 elements, 1.908 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.908 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.15, 0.8, (1.776, 49.6)),  # 1
    (3.5, 2.46, None),
    (-5.844, 0.8, (1.539, 56)),
    (3.7, 0.732, None),
    (11.597, 1.172, (1.669, 20.4)),  # 5
    (-28.998, 0.868, None),
    (INF, 0.171, None),  # 7: stop
    (-30.86, 1.749, (1.516, 54.1)),
    (-3.0, 0.11, None),
    (4.252, 1.834, (1.537, 56.1)),  # 10
    (-11.322, 0.18, None),
    (-9.779, 0.8, (1.668, 20.4)),
    (3.814, 0.13, None),
    (3.787, 2.304, (1.539, 56)),
    (-4.913, 0.6, None),  # 15
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 0.4, (1.5, 67)),
    (INF, 0.991, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.021e-02, -2.859e-03, 2.156e-04, -6.115e-06),
    4: (0.0, 2.226e-02, 3.111e-03, 1.727e-04, -2.586e-04),
    5: (0.0, 4.73e-04, 3.959e-03, -2.932e-04, -2.641e-04),
    6: (0.0, 1.256e-02, 3.401e-03, -9.005e-04, -4.356e-05),
    8: (0.0, 1.14e-02, 6.206e-04, -1.003e-03, 1.386e-04),
    9: (0.0, -3.904e-04, 9.917e-04, -2.298e-04, 0.0),
    10: (0.0, -5.89e-03, 1.229e-03, -2.715e-04, 2.505e-05),
    11: (0.0, -1.914e-02, 1.176e-02, -2.667e-03, 1.958e-04),
    12: (0.0, -1.232e-02, 8.895e-03, -2.3e-03, 1.615e-04),
    13: (0.0, 5.101e-03, -2.769e-03, 2.819e-04, -1.558e-05),
    14: (-0.7631, 1.203e-03, -1.505e-03, 2.413e-04, -1.578e-05),
    15: (-7.579, -3.327e-03, 8.488e-04, -5.874e-05, 3.846e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436368B2/table-11")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 15, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
