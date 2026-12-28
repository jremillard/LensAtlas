"""US12748284B2/embodiment-5: wide-angle lens, 7 elements, 1.278 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.278 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.0939, 2.0982, (1.776, 49.6)),  # 1
    (4.1147, 2.3215, None),
    (-20.5853, 0.7947, (1.539, 56.5)),
    (2.0847, 2.0949, None),
    (-46.0429, 3.36, (1.657, 21.5)),  # 5
    (-4.4261, 0.5536, None),
    (INF, 0.3436, None),  # 7: stop
    (4.6393, 1.3275, (1.52, 74.7)),
    (-2.7953, 0.1724, None),
    (11.8275, 0.28, (1.674, 20.4)),  # 10
    (2.165, 0.2068, None),
    (4.1713, 2.6477, (1.539, 56.5)),
    (-2.4277, 0.1, None),
    (-2.4215, 0.87, (1.657, 21.5)),
    (-3.0219, 0.4646, None),  # 15
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.4646, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.849135e-02, -1.61798e-03, 6.516997e-05, -1.014295e-06),
    4: (0.0, 1.86472e-02, 4.142165e-03, 1.653208e-03, -4.331883e-04),
    5: (0.0, -5.446925e-03, 1.129655e-03, -5.726133e-04, 6.859103e-05),
    6: (0.0, 1.74716e-03, -6.120519e-04, 3.490581e-04, -3.09558e-05),
    8: (0.0, -1.376905e-03, -1.339332e-03, -2.009276e-04, -8.022427e-04),
    9: (0.0, -7.616649e-03, 7.427435e-04, -9.123688e-04, -2.565169e-04),
    10: (0.0, -8.208224e-02, 1.160298e-02, -1.475888e-03, 5.782955e-04),
    11: (0.0, -6.46106e-02, 7.864177e-03, -1.798978e-04, -1.646844e-04),
    12: (0.0, 5.559983e-03, -4.437868e-03, 1.032838e-03, -9.195085e-05),
    13: (0.0, -3.757198e-02, 2.459955e-02, -4.524837e-03, 3.275781e-04),
    14: (0.0, 1.484307e-03, 1.312264e-02, -3.229362e-03, 1.93787e-04),
    15: (0.0, 3.928181e-02, -6.958779e-03, 4.762347e-04, -7.546498e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12748284B2/embodiment-5")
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
