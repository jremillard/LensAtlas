"""US11977273B2/embodiment-5: miniature camera lens, 3 elements, 1.22 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.22 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.049, None),  # 1: stop
    (0.638, 0.241, (1.544, 56)),
    (8.318, 0.153, None),
    (-0.283, 0.138, (1.643, 22.5)),
    (-0.299, 0.025, None),  # 5
    (2.373, 0.237, (1.544, 56)),
    (1.502, 0.634, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.3259, 8.477e-01, 4.296e+01, -1.1677e+03, 7.8794e+03, 8.0877e+04, -1.719e+06, 7.9675e+06),
    3: (486.45, -2.3605e+00, -2.5585e+01, -1.5862e+02, 2.2662e+03, 5.8761e+03, -1.757e+04, -6.27e+05),
    4: (-0.52581, -7.251e-01, 4.4675e+01, 1.0083e+03, -1.009e+03, -1.09e+05, 7.473e+05, -1.473e+06),
    5: (-2.9699, -6.5713e+00, 5.1545e+01, 3.2966e+02, 1.2557e+03, -1.862e+04, -7.172e+04, 4.8428e+05),
    6: (12.916, -8.3139e-01, 2.9802e+00, -1.0549e+01, -8.5934e+00, 3.8486e+01, 2.9541e+02, -6.4886e+02),
    7: (-47.695, -1.8677e+00, 1.0621e+01, -4.1973e+01, 7.0757e+01, 6.7321e+01, -4.8144e+02, 5.7539e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11977273B2/embodiment-5")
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
