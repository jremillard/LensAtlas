"""US9468358B2/example-1: wide-angle lens, 3 elements, 1.008 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.008 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.5242, (1.864, 40.58)),  # 1
    (0.6751, 0.3728, None),
    (INF, 0.0459, None),  # 3: stop
    (5.947, 0.6553, (1.53112, 55.37)),
    (-0.7419, 0.131, None),  # 5
    (2.7243, 0.5766, (1.53389, 55.96)),
    (-3.1024, 1.1899, None),
    (INF, 0.9174, (1.51633, 64.14)),
    (INF, -0.058683, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (0.0, 1.2741306e-04, 2.5607857e-01, 3.2402306e-01, 3.1244436e+00, 6.0098209e+01, -4.1277419e+02, 1.3567278e+03, -1.7084266e+03, -2.7754872e+03, -1.0708297e+04, 1.7182662e+05, -6.1436374e+05, 9.7689717e+05, -6.0704449e+05),
    4: (0.0, 1.3281454e-02, -4.88844e-01, 1.886401e+00, -4.1730402e+00, 1.7797155e+01, -2.5998965e+02, 2.0997277e+03, -1.0704213e+04, 4.0364632e+04, -1.8619877e+05, 1.1106786e+06, -4.7581643e+06, 1.1032494e+07, -1.0495234e+07),
    5: (-0.68446242, -1.4050063e-02, 3.3490303e-01, -1.5969946e+01, 1.3362247e+02, -5.142276e+02, 6.3781099e+02, 1.2645963e+03, -3.686589e+03, 9.3315829e+03, -7.1411988e+04, 2.4018221e+05, -3.5281983e+05, 2.1889075e+05, -3.6297682e+04),
    6: (5.6843897, -1.9719488e-03, -2.1505182e-01, -4.1862966e+00, 3.1601343e+01, -7.8199979e+01, -6.6395949e+01, 7.4213336e+02, -1.2538245e+03, -1.2940128e+01, 1.4740088e+03, -6.6566598e+00, -7.9482538e+02, -1.5227731e+03, 1.5991612e+03),
}  # fmt: skip

ELEMENTS = {1: 1}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9468358B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 7, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[6:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
