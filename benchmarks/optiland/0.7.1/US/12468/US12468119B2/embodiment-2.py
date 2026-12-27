"""US12468119B2/embodiment-2: miniature camera lens, 5 elements, 2.83 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.83 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.079, None),  # 1: stop
    (2.0975, 0.738, (1.544, 56)),
    (8.4633, 0.183, None),
    (INF, 0.084, None),
    (3.6826, 0.233, (1.686, 18.4)),  # 5
    (4.1267, 0.263, None),
    (-2.7309, 0.57, (1.544, 56)),
    (-9.0812, -0.137, None),
    (INF, 0.18, None),
    (1.2137, 0.429, (1.566, 37.4)),  # 10
    (1.8597, 0.19, None),
    (0.7213, 0.39, (1.562, 44.6)),
    (0.6092, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.23, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (2.03837, -4.884194297e-02, -5.180587547e-02, 1.702971034e-01, -8.592690874e-01, 1.678898979e+00, -1.207930235e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-20.5322, -1.223597736e-01, -1.157974182e-01, 6.73278205e-01, -2.948493799e+00, 6.291873343e+00, -6.785652023e+00, 3.096693225e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (11.9046, -2.132970892e-01, -4.370842521e-01, 9.68404966e-01, -2.437859585e+00, 2.806170429e+00, -9.509654202e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-6.70198, 1.795192492e-02, -7.377212538e-01, 2.277253735e+00, -5.438296718e+00, 8.545373429e+00, -8.062365805e+00, 4.217832805e+00, -9.322816322e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 2.676035869e-01, -7.403478276e-01, 5.182700502e-01, 4.351604048e+00, -1.77177388e+01, 3.349340203e+01, -3.661952588e+01, 2.351227665e+01, -8.189114965e+00, 1.188369716e+00, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.886640988e-01, -2.229225513e+00, 1.057739343e+01, -2.81043401e+01, 4.938204871e+01, -5.870345975e+01, 4.649815229e+01, -2.337773079e+01, 6.707058943e+00, -8.298749447e-01, 0.0, 0.0, 0.0, 0.0),
    10: (-8.9134, 3.196296446e-01, -2.135221019e+00, 7.842539724e+00, -2.138000804e+01, 4.364673345e+01, -6.569216359e+01, 7.167891106e+01, -5.612241041e+01, 3.115274768e+01, -1.197189096e+01, 3.033273948e+00, -4.563443112e-01, 3.089296799e-02, 0.0),
    11: (0.0, -1.15451453e+00, 4.784668694e+00, -1.545033502e+01, 3.502730484e+01, -5.500137791e+01, 6.061828327e+01, -4.781465393e+01, 2.735608086e+01, -1.139505499e+01, 3.429107171e+00, -7.282352995e-01, 1.038610868e-01, -8.956181333e-03, 3.53988598e-04),
    12: (-4.84604, -8.972181628e-01, 7.696374579e-02, 2.014973712e+00, -2.983176043e+00, 1.591847082e+00, 3.69725546e-01, -1.097544461e+00, 7.827582291e-01, -3.22415639e-01, 8.635597893e-02, -1.533775949e-02, 1.751536468e-03, -1.168523999e-04, 3.469651636e-06),
    13: (-2.47078, -8.83698435e-01, 1.46300224e+00, -1.601664697e+00, 1.269661861e+00, -7.714227362e-01, 3.725496216e-01, -1.442198889e-01, 4.407311217e-02, -1.03438752e-02, 1.803540613e-03, -2.241083398e-04, 1.865613741e-05, -9.291189632e-07, 2.087511711e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468119B2/embodiment-2")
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
