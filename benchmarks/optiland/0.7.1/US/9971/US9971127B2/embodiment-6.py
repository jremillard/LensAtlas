"""US9971127B2/embodiment-6: camera lens, 7 elements, 3.714 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.714 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.395572, 2.502, (1.517, 64.2)),  # 1
    (9.895564402, 6.448, None),
    (-50.53624354, 2.081, (1.517, 64.2)),
    (6.573286609, 8.42, None),
    (24.92472538, 12.864, (1.565, 58)),  # 5
    (-8.687444677, -1.233, None),
    (INF, 1.283, None),  # 7: stop
    (9.646159075, 6.395, (1.517, 64.2)),
    (-12.12977359, 0.05, None),
    (-42.02401278, 1.473, (1.65, 21.4)),  # 10
    (5.111986966, 1.465, None),
    (11.31865697, 1.738, (1.497, 81.61)),
    (-152.6762488, 1.74, None),
    (8.904426344, 2.955, (1.497, 81.61)),
    (69.07278594, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-27.89256, 1.49998e-04, -2.861642e-06, 5.906651e-08, 3.47131e-10),
    6: (-4.698811, -5.092334e-04, 1.354344e-05, -2.914722e-07, 3.827772e-09),
    10: (50.0, -5.624739e-04, 5.108089e-06, 7.292896e-09, -5.448557e-10),
    11: (-2.719616, 9.508751e-04, -3.254204e-05, 1.433719e-06, -2.493233e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9971127B2/embodiment-6")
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
