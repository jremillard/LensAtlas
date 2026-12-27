"""US10520705B2/embodiment-4: miniature camera lens, 6 elements, 4.54 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.54 / 1.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.709, 0.837, (1.545, 56.1)),  # 1
    (9.163, 0.086, None),
    (INF, -0.009, None),  # 3: stop
    (53.006, 0.234, (1.66, 20.4)),
    (5.29, 0.244, None),  # 5
    (INF, 0.162, None),
    (11.142, 0.325, (1.614, 26)),
    (7.586, 0.187, None),
    (-80.0, 0.26, (1.614, 26)),
    (-23.435, 0.465, None),  # 10
    (4.325, 0.658, (1.544, 56)),
    (-7.563, 0.376, None),
    (6.854, 0.36, (1.534, 55.9)),
    (1.608, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.41527, -2.0322e-02, 1.0859e-01, -1.7879e-01, 1.5237e-01, -6.3707e-02, 9.5816e-03, 0.0, 0.0, 0.0),
    2: (0.0, -4.4893e-02, 2.3277e-02, 3.3532e-03, -1.0735e-02, 2.6474e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-40.083, -4.92e-02, 1.3202e-01, -1.2912e-01, 1.0472e-01, -5.1269e-02, 1.2438e-02, 0.0, 0.0, 0.0),
    5: (6.832, -2.7142e-02, 2.1177e-01, -3.9773e-01, 5.367e-01, -3.8711e-01, 1.2109e-01, 0.0, 0.0, 0.0),
    7: (52.186, -1.3213e-01, 1.277e-01, -2.7272e-01, 2.9005e-01, -1.8385e-01, 5.318e-02, 0.0, 0.0, 0.0),
    8: (11.38, -1.5423e-01, 1.2403e-01, -1.2806e-01, 4.3461e-02, -8.7854e-03, 4.2552e-03, 0.0, 0.0, 0.0),
    9: (-49.316, -1.8083e-01, 4.5201e-02, 1.7956e-01, -2.5466e-01, 1.3673e-01, -2.7508e-02, 0.0, 0.0, 0.0),
    10: (-5.3268, -1.738e-01, 8.0143e-02, -1.207e-02, 3.0748e-02, -2.8237e-02, 9.066e-03, -1.0073e-03, 0.0, 0.0),
    11: (-0.33884, -1.2452e-02, -4.4651e-02, 3.5812e-02, -1.65e-02, 4.0686e-03, -4.5959e-04, 6.4216e-06, 2.9513e-06, -1.7786e-07),
    12: (-69.278, 7.2481e-02, -9.6199e-02, 6.6194e-02, -2.7702e-02, 7.2214e-03, -1.176e-03, 1.1486e-04, -6.0486e-06, 1.2894e-07),
    13: (-18.445, -2.4709e-01, 1.0707e-01, -1.8969e-02, 5.5482e-04, 3.1058e-04, -4.7817e-05, 2.5246e-06, -1.4128e-08, -2.0017e-09),
    14: (-6.8408, -1.4906e-01, 6.9513e-02, -2.0107e-02, 3.6571e-03, -4.2845e-04, 3.1215e-05, -1.2089e-06, 1.3034e-08, 3.1465e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520705B2/embodiment-4")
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
