"""US9989739B2/table-19: camera lens, 7 elements, 3.382 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.382 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (95.15383091, 5.626, (1.497, 81.61)),  # 1
    (10.77981258, 6.162, None),
    (2669.769895, 1.949, (1.497, 81.61)),
    (6.899143101, 3.645, None),
    (57.28991271, 18.343, (1.702, 41.15)),  # 5
    (-12.75697786, 0.393, None),
    (INF, -0.343, None),  # 7: stop
    (5.537403746, 3.795, (1.497, 81.61)),
    (-41.19487234, 0.366, None),
    (58.63524425, 0.922, (1.65, 21.4)),  # 10
    (5.135704603, 0.746, None),
    (8.874664778, 3.236, (1.565, 58)),
    (-16.41217371, 1.206, None),
    (21.17676571, 2.515, (1.65, 21.4)),
    (15.17054754, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.12, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-50.0, -4.60927e-03, 3.495656e-04, -1.325821e-05, 2.013177e-07),
    11: (0.6430502, -6.101545e-03, 3.422638e-04, -1.680643e-05, 3.986143e-07),
    12: (3.044493, -1.376454e-03, -1.392524e-04, 5.416759e-06, -4.7991e-07),
    13: (13.53321, -1.428821e-03, 1.737613e-05, -4.580032e-06, 1.035101e-07),
    14: (25.52806, -4.602102e-03, -2.777728e-05, -6.573937e-06, 3.873176e-08),
    15: (-0.8540344, -1.465394e-03, -6.377784e-05, -5.984865e-08, 3.537756e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989739B2/table-19")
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
