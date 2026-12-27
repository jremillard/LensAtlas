"""US9823450B2/embodiment-4: camera lens, 5 elements, 2.712 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.712 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.16194394, 3.033, (1.591, 66.52)),  # 1
    (2.204042949, 4.149, None),
    (5.812726679, 0.72, (1.675, 55.68)),
    (-5.012562823, 0.0, None),
    (INF, 1.79, None),  # 5: stop
    (-6.134754874, 0.498, (1.65, 21.4)),
    (3.980260475, 0.05, None),
    (4.570306869, 2.681, (1.563, 57.96)),
    (-2.447956936, 0.05, None),
    (11.93697901, 1.594, (1.565, 58)),  # 10
    (16.43435637, 0.5, None),
    (INF, 0.7, (1.517, 64.13)),
    (INF, 1.393, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2.177089, -3.468464e-02, -6.596292e-04, 7.62449e-04, -1.914691e-04),
    7: (0.2273836, -2.990485e-02, 4.182255e-03, -5.063976e-04, 1.653376e-05),
    8: (1.039037, -1.195717e-02, 1.279357e-03, -8.69018e-05, 3.042786e-06),
    9: (-1.002461, -4.888592e-04, 7.284707e-06, -2.305995e-05, 1.746632e-05),
    10: (13.61607, 2.31297e-04, -8.562662e-06, -6.952614e-06, -9.701009e-07),
    11: (29.78866, -6.228958e-05, 4.067472e-05, 1.259237e-05, 1.30601e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823450B2/embodiment-4")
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
