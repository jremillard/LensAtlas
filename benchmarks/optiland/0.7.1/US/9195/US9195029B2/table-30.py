"""US9195029B2/table-30: miniature camera lens, 6 elements, 5.183 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.183 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.03, None),  # 1: stop
    (2.8129, 0.582, (1.547, 56.1)),
    (-100.0, 0.112, None),
    (9.0359, 0.526, (1.547, 56.1)),
    (-3.8048, 0.1, None),  # 5
    (-4.5721, 0.736, (1.62, 25.6)),
    (6.8279, 0.518, None),
    (-1.9263, 0.777, (1.547, 56.1)),
    (-1.5686, 0.119, None),
    (-1.9306, 0.52, (1.547, 56.1)),  # 10
    (-2.7908, 0.395, None),
    (2.1374, 0.8, (1.547, 56.1)),
    (1.4874, 0.556, None),
    (INF, 0.3, (1.519, 64.2)),
    (INF, 0.547, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.5e-02, -2e-03, -3.9e-02, 3.6e-02, -2.5e-02, 7e-03),
    3: (0.0, -3.3e-02, -1.2e-02, -2.6e-02, 2.5e-02, -8e-03, 1e-03),
    4: (0.0, -1.6e-02, 1e-03, -2.5e-02, 2.6e-02, -3e-03, -1e-03),
    5: (-1.024, -2.3e-02, 1e-03, -1.5e-02, 1.9e-02, -6e-03, 1e-03),
    6: (0.0, 1.8e-02, -2.1e-02, 9e-03, 6e-03, -3e-03, 0.0),
    7: (0.0, 4.9e-02, -1.2e-02, 8e-03, -3e-03, 2e-03, 0.0),
    8: (-4.751, -1.02e-01, 5.6e-02, -1.8e-02, 1e-02, -2e-03, 0.0),
    9: (-0.64, -1.8e-02, 4.3e-02, -1.7e-02, 6e-03, -1e-03, 0.0),
    10: (0.0, 3e-02, -8e-03, -2e-03, 0.0, 0.0, 0.0),
    11: (0.0, -1.9e-02, -1e-03, -1e-03, 0.0, 0.0, 0.0),
    12: (-3.986, -8.8e-02, 2.8e-02, -6e-03, 1e-03, 0.0, 0.0),
    13: (-3.408, -5e-02, 1.5e-02, -3e-03, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9195029B2/table-30")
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
# From surface 13, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[12:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
