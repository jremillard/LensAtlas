"""US12461342B2/table-9: miniature camera lens, 7 elements, 1.902 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.902 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.551, 0.8, (1.776, 49.6)),  # 1
    (3.596, 2.52, None),
    (-8.744, 0.8, (1.539, 56)),
    (4.652, 1.189, None),
    (-13.895, 1.21, (1.613, 26.9)),  # 5
    (-3.759, 0.846, None),
    (-4.566, 1.551, (1.621, 63.9)),
    (-3.026, 0.11, None),
    (INF, 0.194, None),  # 9: stop
    (3.879, 1.875, (1.539, 56)),  # 10
    (-3.155, 0.11, None),
    (-3.487, 0.8, (1.646, 23.5)),
    (3.54, 0.351, None),
    (4.627, 2.138, (1.539, 56)),
    (-4.643, 0.6, None),  # 15
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 0.4, (1.5, 67)),
    (INF, 0.605, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.6607e-02, -2.656e-03, 1.8046e-04, -4.5935e-06),
    4: (0.0, 2.2258e-02, -2.2668e-04, -3.1969e-04, 0.0),
    5: (0.0, -3.187e-03, 2.9622e-03, -4.7754e-04, 0.0),
    6: (0.0, 1.0008e-02, 1.3047e-03, -4.1102e-04, 4.3019e-05),
    7: (0.0, 1.0492e-02, -3.9427e-03, 6.6218e-05, 6.7837e-06),
    8: (0.0, -5.9628e-04, -2.1663e-04, 3.4241e-05, 0.0),
    10: (0.0, -5.8152e-03, 4.8984e-04, 3.0715e-04, -4.8946e-05),
    11: (0.0, -8.7467e-03, 1.0508e-02, -2.7726e-03, 2.0467e-04),
    12: (0.0, -9.3447e-03, 1.0221e-02, -2.9155e-03, 1.2953e-04),
    13: (0.0, -5.4431e-03, 2.0035e-03, -3.8528e-04, 1.2886e-05),
    14: (-1.3809, -5.3928e-03, 1.4448e-03, -2.373e-04, 1.0567e-05),
    15: (-3.5799, 1.1199e-03, 3.5597e-04, -1.1135e-04, -1.315e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12461342B2/table-9")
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
