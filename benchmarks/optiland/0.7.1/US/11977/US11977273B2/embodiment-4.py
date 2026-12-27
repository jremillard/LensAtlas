"""US11977273B2/embodiment-4: miniature camera lens, 3 elements, 1.2 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.2 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.038, None),  # 1: stop
    (0.721, 0.285, (1.544, 56)),
    (-2.109, 0.165, None),
    (-0.331, 0.187, (1.544, 56)),
    (-0.329, 0.079, None),  # 5
    (1.401, 0.195, (1.544, 56)),
    (0.598, 0.084, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.13, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.3681, 5.203e-02, 3.4565e+01, -5.8406e+02, -1.1821e+03, 2.491e+04, 5.5585e+05, -5.228e+06),
    3: (24.58, -1.8664e+00, -1.8272e+01, 9.3994e+01, 6.6402e+02, -1.9859e+03, -4.869e+04, 8.3694e+04),
    4: (-0.97884, -5.9509e-01, 2.0953e+01, 5.87e+02, -3.6009e+03, -6.957e+03, 2.2021e+04, 1.4661e+05),
    5: (-3.6797, -4.7926e+00, 5.105e+01, 9.7087e+01, 3.5696e+01, -5.4133e+03, -1.148e+04, 9.1373e+04),
    6: (2.7071, -2.6972e+00, 8.7477e+00, -2.2301e+01, -2.3357e+01, 3.0097e+02, -6.962e+02, 5.5261e+02),
    7: (-10.466, -1.4048e+00, 2.9759e+00, -4.4865e+00, -2.917e+00, 7.163e+00, 1.2846e+01, -2.6628e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11977273B2/embodiment-4")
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
# From surface 7, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[6:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
