"""US12436368B2/table-9: miniature camera lens, 7 elements, 1.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.848, 0.8, (1.776, 49.6)),  # 1
    (3.5, 2.286, None),
    (-7.303, 0.8, (1.539, 56)),
    (3.7, 0.786, None),
    (15.919, 1.084, (1.669, 20.4)),  # 5
    (-13.106, 0.827, None),
    (INF, 0.313, None),  # 7: stop
    (-9.392, 1.817, (1.528, 52.2)),
    (-3.0, 0.11, None),
    (4.133, 2.074, (1.537, 56.1)),  # 10
    (-4.804, 0.18, None),
    (-5.251, 0.8, (1.668, 20.4)),
    (4.476, 0.11, None),
    (4.348, 2.332, (1.539, 56)),
    (-5.209, 0.6, None),  # 15
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 0.4, (1.5, 67)),
    (INF, 0.78, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.882e-02, -2.311e-03, 1.443e-04, -3.196e-06),
    4: (0.0, 2.307e-02, 1.675e-03, 1.124e-03, -4.025e-04),
    5: (0.0, 1.217e-03, 4.528e-03, -6.745e-04, -2.125e-04),
    6: (0.0, 1.343e-02, 3.248e-03, -1.251e-03, -1.488e-05),
    8: (0.0, 1.477e-02, -2.914e-03, 3.216e-04, -2.271e-04),
    9: (0.0, -7.219e-04, 1.251e-03, -3.916e-04, 0.0),
    10: (0.0, -7.446e-03, 1.807e-03, -3.336e-04, 2.8e-05),
    11: (0.0, -1.832e-02, 1.166e-02, -2.431e-03, 1.633e-04),
    12: (0.0, -1.232e-02, 8.755e-03, -2.173e-03, 1.351e-04),
    13: (0.0, 4.881e-03, -1.696e-03, 7.696e-05, -1.52e-06),
    14: (-0.5563, -4.831e-04, -7.304e-05, -1.818e-05, 2.392e-07),
    15: (-7.701, -4.035e-03, 9.157e-04, -7.547e-05, 1.413e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436368B2/table-9")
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
