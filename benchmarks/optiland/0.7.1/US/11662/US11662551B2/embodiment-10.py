"""US11662551B2/embodiment-10: miniature camera lens, 4 elements, 2.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.217, None),  # 1: stop
    (0.834, 0.528, (1.515, 56.6)),
    (3.044, 0.073, None),
    (5.533, 0.19, (1.705, 14)),
    (2.695, 0.103, None),  # 5
    (INF, 0.122, None),
    (-64.663, 0.352, (1.698, 16.3)),
    (14.29, 0.28, None),
    (1.41, 0.472, (1.559, 40.4)),
    (1.055, 0.3, None),  # 10
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.266, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.97323, 1.0672e-01, 1.3641e+00, -8.6971e+00, 3.0697e+01, -4.7696e+01, 2.3746e+01, 0.0, 0.0),
    3: (23.658, -3.0258e-01, 2.1364e+00, -2.1697e+01, 9.7932e+01, -1.5268e+02, -2.9026e+01, 0.0, 0.0),
    4: (65.424, -3.4332e-01, 3.4012e+00, -2.4619e+01, 1.0303e+02, -1.4802e+02, -3.3107e+01, 0.0, 0.0),
    5: (9.117, -1.3472e-01, 9.9311e-01, 4.0601e+00, -4.2578e+01, 1.6582e+02, -1.9638e+02, 0.0, 0.0),
    7: (-90.0, -6.8277e-01, 3.3801e+00, -3.6384e+01, 2.7893e+02, -1.3982e+03, 3.7798e+03, -4.2606e+03, 0.0),
    8: (-79.074, -9.7471e-01, 4.0196e+00, -1.3257e+01, 2.9285e+01, -3.6853e+01, 2.2691e+01, -4.997e+00, 0.0),
    9: (-7.2111, -1.3787e+00, 3.247e+00, -7.9143e+00, 1.4694e+01, -1.6222e+01, 1.0158e+01, -3.3564e+00, 4.5468e-01),
    10: (-2.8691, -9.416e-01, 1.7795e+00, -2.7886e+00, 2.9366e+00, -1.9434e+00, 7.5315e-01, -1.4683e-01, 9.5841e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11662551B2/embodiment-10")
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
