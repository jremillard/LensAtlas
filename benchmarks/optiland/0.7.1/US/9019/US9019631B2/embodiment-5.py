"""US9019631B2/embodiment-5: miniature camera lens, 2 elements, 2.86 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.081, None),  # 1: stop
    (1.198, 0.469, (1.544, 55.9)),
    (40.0, 0.727, None),
    (-7.8, 1.204, (1.64, 23.3)),
    (3.287, 0.3, None),  # 5
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.321, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.2343, -9.1659e-02, 1.0572e+00, -7.6786e+00, 2.2198e+01, -2.6706e+01, 0.0),
    3: (-1.0, -9.3633e-02, -1.1281e+00, 3.3364e+00, -6.2103e+00, 2.4338e+00, 0.0),
    4: (2.2607, -4.0286e-01, -1.4048e+00, 5.7029e+00, -1.0477e+01, -4.8128e-01, 0.0),
    5: (3.7183, -2.6132e-01, 2.1298e-01, -1.9223e-01, 1.2442e-01, -5.2787e-02, 9.6901e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019631B2/embodiment-5")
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
