"""US9864169B2/embodiment-3: miniature camera lens, 4 elements, 3.452 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.452 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.52515845, 0.3, (1.62, 60.32)),  # 1
    (4.093262432, 10.241, None),
    (6.001165678, 1.2, (1.544, 56.09)),
    (-5.957161161, 0.025, None),
    (INF, 2.641, None),  # 5: stop
    (-5.265819766, 0.573, (1.642, 22.46)),
    (4.275674312, 0.331, None),
    (4.59616811, 2.5, (1.544, 56.09)),
    (-3.423786719, 2.439, None),
    (INF, 0.7, (1.517, 64.13)),  # 10
    (INF, 2.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.043291, -3.169419e-04, 2.332845e-05, -1.218823e-05, 1.112953e-06),
    4: (-1.766683, 2.114466e-03, -1.104301e-04, 1.478916e-06, 5.921332e-07),
    6: (0.0, -8.856251e-03, -3.746985e-05, 2.586456e-05, -5.476836e-06),
    7: (0.0, -1.98301e-02, 1.737852e-03, -1.894962e-04, 6.879498e-06),
    8: (-0.08901162, -1.053899e-02, 9.995215e-04, -7.27787e-05, 2.981832e-06),
    9: (-0.4746839, 2.461879e-03, 8.453249e-05, 2.227315e-05, 1.160949e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864169B2/embodiment-3")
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
