"""US9488808B1/embodiment-3: miniature camera lens, 6 elements, 6.32 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.32 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.374, None),  # 1: stop
    (1.666, 0.678, (1.544, 55.9)),
    (128.006, 0.058, None),
    (18.721, 0.33, (1.65, 21.4)),
    (3.127, 0.297, None),  # 5
    (10.989, 0.512, (1.65, 21.4)),
    (44.874, 0.137, None),
    (-55.952, 0.305, (1.535, 55.7)),
    (5.939, 0.35, None),
    (10.073, 0.473, (1.614, 25.6)),  # 10
    (14.648, 1.572, None),
    (-2.65, 0.483, (1.535, 55.7)),
    (-6.36, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.297, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.8926, 1.5513e-01, -9.2786e-02, 6.4811e-02, -2.7874e-02, 4.1702e-03, -7.4284e-04, 0.0),
    3: (-90.0, -1.0983e-01, 3.5001e-01, -5.1777e-01, 3.9711e-01, -1.5903e-01, 2.561e-02, 0.0),
    4: (9.9788, -1.676e-01, 5.2862e-01, -7.5912e-01, 6.1176e-01, -2.6306e-01, 4.5981e-02, 0.0),
    5: (7.7802, -1.592e-01, 3.5611e-01, -3.7882e-01, 2.2541e-01, 8.7241e-02, -1.4784e-01, 0.0),
    6: (89.282, -1.4218e-01, 2.012e-01, -2.2099e-02, 1.6488e-02, -2.1009e-03, -2.2128e-02, 0.0),
    7: (90.0, -1.9047e-01, 3.183e-01, -1.5281e-01, -6.0484e-02, 2.4016e-01, -1.3103e-01, 0.0),
    8: (90.0, -1.9565e-01, 4.8597e-01, -5.5848e-01, 2.771e-01, 3.261e-02, -5.5172e-02, 0.0),
    9: (-45.413, -1.1113e-01, 4.1151e-01, -5.5621e-01, 4.0238e-01, -1.5222e-01, 2.5697e-02, 0.0),
    10: (61.259, -2.1663e-01, 1.7081e-01, -9.1516e-02, 2.5964e-02, -4.0975e-03, -1.2688e-03, 0.0),
    11: (73.183, -1.2277e-01, 9.0472e-02, -5.5362e-02, 3.3813e-02, -1.5061e-02, 3.5288e-03, -3.4536e-04),
    12: (0.15394, -1.0998e-01, 1.0696e-01, -6.1176e-02, 1.918e-02, -2.9561e-03, 1.9352e-04, -2.3804e-06),
    13: (-4.942, -1.2545e-01, 9.0335e-02, -4.0521e-02, 9.7552e-03, -1.1967e-03, 4.7395e-05, 2.1813e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488808B1/embodiment-3")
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
