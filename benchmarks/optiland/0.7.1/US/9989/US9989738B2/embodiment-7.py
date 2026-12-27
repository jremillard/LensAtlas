"""US9989738B2/embodiment-7: camera lens, 7 elements, 2.618 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.618 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (178.973353, 3.102, (1.497, 81.61)),  # 1
    (13.539109, 6.903, None),
    (60.02295633, 2.935, (1.565, 58)),
    (3.922568102, 6.198, None),
    (9.255788996, 13.637, (1.65, 21.4)),  # 5
    (13.27777779, 0.914, None),
    (INF, -0.331, None),  # 7: stop
    (5.837873031, 5.026, (1.565, 58)),
    (-4.586563484, 0.05, None),
    (29.98386361, 1.165, (1.65, 21.4)),  # 10
    (4.207391885, 1.494, None),
    (18.97813447, 3.623, (1.723, 37.994)),
    (-10.16844436, 0.239, None),
    (13.72691302, 3.014, (2.001, 29.13)),
    (18.70224966, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.742, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-42.32538, 2.420542e-05, -2.887635e-07, 1.530611e-09, -6.097639e-12),
    4: (-0.8375439, -7.973452e-04, -2.10662e-07, 2.324071e-08, -8.927645e-10),
    5: (-1.6759, 4.679376e-05, 6.231201e-08, 3.463774e-08, -2.921895e-10),
    6: (-14.64096, -3.025113e-04, 1.216878e-04, -7.306924e-06, 4.66575e-07),
    8: (-7.948852, 2.717067e-03, -2.466672e-04, 1.759694e-05, -8.571144e-07),
    9: (-6.17716, -2.808961e-03, -9.010517e-06, 4.266835e-06, -2.548929e-07),
    10: (7.652971, -5.060586e-03, 1.091951e-04, -5.391137e-06, 5.402308e-08),
    11: (-6.432374, 1.625454e-04, -1.573858e-05, 2.240047e-06, -5.127869e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989738B2/embodiment-7")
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
