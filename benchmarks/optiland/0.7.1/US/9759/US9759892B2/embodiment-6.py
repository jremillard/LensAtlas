"""US9759892B2/embodiment-6: wide-angle lens, 5 elements, 2.98 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.98 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (265.513, 0.892, (1.544, 56)),  # 1
    (2.41, 2.043, None),
    (-26.246, 3.2, (1.639, 23.5)),
    (-31.894, 0.47, None),
    (-60.848, 1.018, (1.544, 56)),  # 5
    (-3.822, -0.297, None),
    (INF, 2.118, None),  # 7: stop
    (4.228, 3.315, (1.544, 56)),
    (-2.25, 0.121, None),
    (-1.636, 0.547, (1.639, 23.5)),  # 10
    (-4.864, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.039, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 2.2088e-03, -1.6889e-04, 5.8802e-06, -6.8e-08, -1.8707e-11),
    2: (-0.91836, 1.2597e-02, -3.5259e-04, 5.5656e-04, -5.6132e-05, 4.3259e-18),
    3: (38.347, -5.6443e-04, 3.6732e-04, -2.8821e-04, 4.1424e-06, 0.0),
    4: (-79.269, 2.2529e-02, -9.0532e-04, -5.7969e-04, 1.3589e-04, 0.0),
    5: (99.0, 2.4837e-02, -3.0108e-03, -2.7971e-04, 1.1093e-04, 0.0),
    6: (0.41736, 1.1782e-03, -1.6949e-04, -1.9268e-04, 5.0712e-05, 0.0),
    8: (1.4622, -6.1491e-03, -5.5244e-04, 3.6965e-06, -2.1554e-05, 0.0),
    9: (-0.54658, 1.0499e-04, 3.667e-03, -5.2793e-04, 3.2697e-05, 0.0),
    10: (-0.72154, 3.9123e-02, -4.0368e-03, 4.7049e-04, -6.0446e-06, 0.0),
    11: (-1.0, 3.0532e-02, -5.0863e-03, 5.1338e-04, -2.1734e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9759892B2/embodiment-6")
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
