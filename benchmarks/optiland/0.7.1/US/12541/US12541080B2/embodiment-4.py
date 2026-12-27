"""US12541080B2/embodiment-4: telephoto lens, 4 elements, 18.3 mm, f/3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 18.3 / 3.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.837, None),  # 1: stop
    (4.6972, 1.523, (1.545, 56.1)),
    (24.5817, 1.13, None),
    (-4.0388, 1.224, (1.639, 23.5)),
    (-12.9312, 1.545, None),  # 5
    (2.7131, 0.65, (1.639, 23.5)),
    (2.28, 0.454, None),
    (INF, -0.145, None),
    (3.8546, 0.689, (1.62, 36.3)),
    (6.9965, 6.411, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.383, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.2855814, 5.43918937e-04, 1.17524302e-04, -5.21537946e-05, 7.39203529e-06, 3.26961486e-07, -8.41620196e-08, 0.0),
    3: (-97.50803, 4.92337744e-03, 1.02310006e-04, -2.12221262e-04, 2.20201915e-05, 1.33890377e-05, -2.98959287e-06, 1.53756199e-07),
    4: (-7.124465, 3.72488617e-03, 9.26455501e-04, -1.56697614e-03, 7.33153579e-04, -1.60913663e-04, 1.73911385e-05, -7.77119111e-07),
    5: (23.62088, 3.4540587e-03, 2.21349414e-03, -1.89744511e-03, 7.70542888e-04, -1.58625142e-04, 1.63494038e-05, -6.69291759e-07),
    6: (-5.279537, -1.26720471e-02, 8.09070339e-03, -3.46774076e-03, 7.85115453e-04, -9.96227485e-05, 7.34347834e-06, -3.0834006e-07),
    7: (-6.651058, -3.01639148e-02, 1.72487236e-02, -5.22984942e-03, 1.08975495e-03, -2.86507257e-04, 5.86227076e-05, -4.56556126e-06),
    9: (1.539564, -5.97724218e-02, 1.81837608e-02, -2.75967062e-03, 3.22478179e-05, -1.43759164e-04, 5.79926284e-05, -5.53028947e-06),
    10: (3.35331, -1.58302639e-02, 1.81771828e-03, 1.62317822e-03, -1.18884402e-03, 3.0471076e-04, -3.46856908e-05, 1.44835928e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541080B2/embodiment-4")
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
