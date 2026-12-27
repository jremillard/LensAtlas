"""US10197772B2/embodiment-5: camera lens, 5 elements, 4.05 mm, f/1.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.05 / 1.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.338, 1.9, (1.805, 25.5)),  # 1
    (3.066, 3.057, None),
    (-3.795, 1.287, (1.639, 23.5)),
    (-3.846, 0.08, None),
    (-19.608, 3.9, (1.697, 48.5)),  # 5
    (-5.156, 0.651, None),
    (INF, 2.7, None),  # 7: stop
    (8.38, 3.144, (1.534, 55.9)),
    (-1.002, 0.076, None),
    (-1.022, 1.311, (1.639, 23.5)),  # 10
    (-5.5, 2.0, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.727, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.26049, 8.203e-04, 7.1801e-04, 0.0, 0.0),
    4: (-3.3353, -4.0015e-03, 5.8067e-04, 0.0, 0.0),
    8: (4.3142, 2.2487e-04, 2.3093e-04, -9.0602e-05, 4.6184e-06),
    9: (-6.1537, -2.1233e-03, -1.2998e-03, 2.3414e-04, -9.0121e-06),
    10: (-6.1623, -4.509e-03, -6.932e-04, 2.798e-04, -1.3967e-05),
    11: (-42.934, -3.0627e-03, 8.8081e-04, 7.7878e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10197772B2/embodiment-5")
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
