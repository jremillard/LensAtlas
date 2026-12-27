"""US9798111B2/embodiment-3: miniature camera lens, 5 elements, 4.215 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.215 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.687, None),  # 1: stop
    (2.107858171, 0.641, (1.565, 58)),
    (4.367280319, 0.588, None),
    (2.473705396, 0.2, (1.65, 21.4)),
    (2.211841597, 0.24, None),  # 5
    (12.72336466, 0.459, (1.607, 26.6)),
    (-115.5951023, 0.328, None),
    (-6.85096174, 1.056, (1.565, 58)),
    (-1.004506893, 0.05, None),
    (8.497823382, 0.487, (1.607, 26.6)),  # 10
    (0.992971286, 0.5, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.911, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.5830556, -1.070256e-02, 4.253747e-03, -3.713903e-03, 1.165929e-03, -1.931507e-04, -1.220784e-06),
    3: (3.71291, -7.838198e-03, -2.806486e-03, 4.001564e-03, -1.724823e-03, 1.157773e-04, 7.657999e-05),
    4: (-6.501147, -3.172762e-02, -2.314911e-02, -3.023e-03, -2.085009e-04, -7.055315e-04, 6.982472e-04),
    5: (-1.394533, -5.387515e-02, -6.561042e-03, -1.428945e-03, 2.18371e-03, -1.139975e-04, 8.224819e-05),
    6: (-9.280279, -3.164638e-02, 3.181452e-03, 7.749236e-05, 1.015903e-03, 3.414263e-04, -1.010114e-04),
    7: (-50.0, -2.452898e-02, -1.729713e-02, 2.644143e-03, -1.295418e-05, -1.597281e-04, 2.641922e-04),
    8: (-48.01895, 1.085675e-02, -1.18942e-02, -3.513299e-03, 1.106739e-03, 4.833231e-04, -1.015426e-04),
    9: (-5.058414, -2.637122e-02, 2.898145e-03, 2.940576e-04, -3.652221e-05, -4.75068e-05, 1.244993e-05),
    10: (-45.49012, -5.595745e-02, -3.022457e-03, 2.536217e-03, -3.611607e-04, 3.80171e-05, -2.133418e-05),
    11: (-7.579484, -3.757511e-02, 5.329524e-03, -5.263819e-04, -1.204141e-05, 5.148148e-06, -4.264678e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798111B2/embodiment-3")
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
