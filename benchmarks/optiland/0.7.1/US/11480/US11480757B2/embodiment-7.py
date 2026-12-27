"""US11480757B2/embodiment-7: telephoto lens, 3 elements, 28.22 mm, f/3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 28.22 / 3.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.994, 1.616, (1.566, 37.4)),  # 1
    (20.007, 0.055, None),
    (8.656, 0.814, (1.614, 26)),
    (3.743, 1.329, None),
    (24.681, 0.989, (1.804, 46.6)),  # 5
    (-55.436, -0.02, None),
    (INF, 5.02, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 9.786, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0214, 1.1253e-05, -1.5239e-04, 2.684e-05, -2.5652e-06, 1.4036e-07, -4.1297e-09, 4.594e-11),
    2: (0.0, -3.1455e-03, 8.8774e-04, -1.8551e-04, 2.2826e-05, -1.5924e-06, 5.8485e-08, -8.8379e-10),
    3: (0.0, -5.3999e-03, 1.5974e-03, -3.5418e-04, 4.4949e-05, -3.2303e-06, 1.2322e-07, -1.94e-09),
    4: (-0.5219, -3.7578e-03, 7.8779e-04, -2.3161e-04, 3.649e-05, -3.262e-06, 1.5691e-07, -3.1597e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-7")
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
