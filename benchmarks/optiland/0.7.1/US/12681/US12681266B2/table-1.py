"""US12681266B2/table-1: camera lens, 4 elements, 27.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 27.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (5.5081, 2.005, (1.497, 81.6)),
    (-310.228, 2.985, None),
    (-5.5588, 0.89, (1.639, 23.5)),
    (6.9643, 0.64, None),  # 5
    (11.5227, 0.97, (1.661, 20.4)),
    (-11.337, 0.394, None),
    (13.3793, 0.75, (1.544, 56)),
    (11.8607, 5.0, None),
    (INF, 0.21, (1.518, 64.2)),  # 10
    (INF, 10.286, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-0.9528, 3.277e-04, 1.257e-04, 1.648e-05, -1.073e-05, 1.437e-06, 0.0, 0.0, 0.0, 0.0),
    5: (-3.1, 1.95e-04, 7.398e-04, -1.509e-04, 4.045e-06, 4.971e-06, -4.709e-07, 5.484e-08, 0.0, 0.0),
    6: (0.0, -1.157e-03, 1.511e-03, -8.219e-04, 3.815e-04, -1.246e-04, 2.304e-05, -1.198e-06, -1.72e-07, 1.959e-08),
    7: (0.0, -1.357e-03, 7.943e-04, -5.222e-04, 3.042e-04, -1.192e-04, 2.593e-05, -1.968e-06, -1.401e-07, 2.531e-08),
    8: (0.4005, -3.3e-03, -6.406e-04, 2.869e-05, 5.377e-06, 3.333e-06, -7.272e-07, -2.002e-07, 1.31e-07, -1.54e-08),
    9: (0.7832, -1.519e-03, -4.171e-04, -2.19e-04, 1.371e-04, -2.483e-05, -6.995e-07, 3.776e-07, 1.273e-07, -2.443e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12681266B2/table-1")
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
out["bf"] = paraxial_focus(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
