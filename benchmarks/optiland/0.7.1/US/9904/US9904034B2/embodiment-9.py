"""US9904034B2/embodiment-9: miniature camera lens, 4 elements, 2.38 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.38 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.136, 0.281, (1.535, 55.8)),  # 1
    (3.307, 0.04, None),
    (INF, 0.356, None),  # 3: stop
    (-3.265, 0.22, (1.65, 21.4)),
    (-7.337, 0.238, None),  # 5
    (-3.513, 0.643, (1.535, 55.8)),
    (-0.643, 0.098, None),
    (1.215, 0.25, (1.535, 55.8)),
    (0.459, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.43, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.44683, 5.9346e-02, -9.0959e-02, 6.1201e-01, -1.8662e+00, 0.0, 0.0, 0.0),
    2: (-90.0, 2.5671e-01, -9.4806e-01, 1.3542e+00, -2.0836e+00, 0.0, 0.0, 0.0),
    4: (12.089, -4.0918e-01, 5.5301e-01, -4.5184e+00, 1.2679e+01, -1.2003e+01, 0.0, 0.0),
    5: (88.323, -2.9947e-01, 8.5879e-01, -2.8477e+00, 5.5854e+00, -4.64e+00, 2.7746e+00, 0.0),
    6: (2.3938, -3.9977e-02, 2.8493e-01, -3.7425e-01, 1.743e-01, 2.7187e-02, -2.8e-02, 0.0),
    7: (-1.4805, 5.086e-01, -1.1031e+00, 1.2405e+00, -3.4012e-01, -3.3878e-01, 2.4647e-01, -4.4674e-02),
    8: (-40.503, -1.0498e-01, -1.0917e-01, 1.8736e-01, -1.0151e-01, 2.7627e-02, -3.8438e-03, 2.1754e-04),
    9: (-4.5293, -1.7033e-01, 1.0577e-01, -4.9875e-02, 1.4756e-02, -2.3491e-03, 1.7736e-04, -5.0149e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9904034B2/embodiment-9")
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
