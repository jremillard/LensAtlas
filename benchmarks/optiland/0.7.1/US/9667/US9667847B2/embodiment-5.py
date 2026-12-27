"""US9667847B2/embodiment-5: miniature camera lens, 4 elements, 4.63 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 500.0
STOP = 3
EPD = 4.63 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.216, 0.818, (1.528, 55.7)),  # 1
    (-2.647, -0.094, None),
    (INF, 0.144, None),  # 3: stop
    (-4.187, 0.23, (1.621, 23.5)),
    (1.95, 1.564, None),  # 5
    (-2.0, 0.25, (1.621, 23.5)),
    (-1.614, 0.169, None),
    (-1.168, 0.303, (1.537, 55.9)),
    (-2.826, 0.3, None),
    (INF, 0.21, (1.51, 64.2)),  # 10
    (INF, 0.289, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.5527, 1.569e-01, -1.9574e-03, -1.2157e-01, 2.3247e-01, -1.9964e-01, 2.1385e-02),
    2: (-9.4519, -3.2202e-02, 4.1278e-01, -1.242e+00, 1.7345e+00, -1.2743e+00, 3.7837e-01),
    4: (-16.221, -5.3186e-02, 6.057e-01, -1.2281e+00, 7.961e-01, 6.9729e-01, -7.6602e-01),
    5: (1.1588, 3.3235e-02, -3.3824e-02, 2.8216e+00, -1.16e+01, 2.1676e+01, -1.4256e+01),
    6: (0.1233, -3.4617e-01, -1.4592e-01, 2.0264e+00, -9.3153e+00, 1.378e+01, -6.2103e+00),
    7: (-18.503, -2.6799e-01, 1.4534e+00, -4.8753e+00, 6.5188e+00, -4.1532e+00, 1.1507e+00),
    8: (0.015259, 1.3123e+00, -1.603e+00, 5.0132e-01, 8.1525e-01, -8.5878e-01, 2.7569e-01),
    9: (-1.1926, 4.6841e-01, -7.4439e-01, 5.383e-01, -2.1704e-01, 4.2334e-02, -2.6762e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9667847B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# From surface 9, the last one with power.
out["bf"] = paraxial_focus(build(ROWS, EPD)) + sum(thickness for _, thickness, _ in ROWS[8:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
