"""US9195029B2/table-18: miniature camera lens, 6 elements, 4.44 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.44 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.03, None),  # 1: stop
    (2.9776, 0.653, (1.547, 56.1)),
    (-6.7918, 0.155, None),
    (-9.4028, 0.398, (1.547, 56.1)),
    (-2.7372, 0.1, None),  # 5
    (-2.6918, 0.448, (1.62, 25.6)),
    (-107.9531, 0.539, None),
    (-1.782, 0.726, (1.547, 56.1)),
    (-1.6362, 0.1, None),
    (4.7577, 0.54, (1.547, 56.1)),  # 10
    (3.0549, 0.218, None),
    (1.7245, 0.772, (1.547, 56.1)),
    (1.4507, 0.405, None),
    (INF, 0.3, (1.519, 64.2)),
    (INF, 0.75, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.6e-02, -6e-03, -4.1e-02, 3.6e-02, -2.6e-02, 1e-03),
    3: (22.034, -3.3e-02, -1.8e-02, -2.9e-02, 2.4e-02, -9e-03, 0.0),
    4: (47.548, -1.8e-02, -5e-03, -2.6e-02, 2.6e-02, -3e-03, 0.0),
    5: (-1.413, -2e-02, 7e-03, -1.6e-02, 1.9e-02, -6e-03, 0.0),
    6: (0.0, 2.7e-02, -1.8e-02, 1.3e-02, 7e-03, -3e-03, -1e-03),
    7: (0.0, 3.5e-02, -2.1e-02, 1.1e-02, -2e-03, 1e-03, 0.0),
    8: (-3.97, -8.4e-02, 6e-02, -2e-02, 9e-03, -2e-03, 0.0),
    9: (-0.554, -2.4e-02, 4.3e-02, -1.5e-02, 7e-03, -1e-03, 0.0),
    10: (-0.601, -4e-03, -2e-03, 0.0, 0.0, 0.0, 0.0),
    11: (-8.349, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-4.304, -7.3e-02, 2.6e-02, -6e-03, 1e-03, 0.0, 0.0),
    13: (-3.661, -5.3e-02, 1.5e-02, -3e-03, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9195029B2/table-18")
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
