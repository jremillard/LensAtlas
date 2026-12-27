"""US9223114B2/embodiment-4: miniature camera lens, 5 elements, 1.95 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.95 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.081, None),  # 1: stop
    (1.156, 0.18, (1.64, 23.3)),
    (1.116, 0.079, None),
    (1.774, 0.378, (1.544, 55.9)),
    (-92.674, 0.055, None),  # 5
    (1.918, 0.189, (1.64, 23.3)),
    (2.311, 0.287, None),
    (-0.955, 0.511, (1.544, 55.9)),
    (-0.528, 0.03, None),
    (1.387, 0.376, (1.64, 23.3)),  # 10
    (0.574, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.256, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.3385, -1.4504e-01, 3.5661e+00, -4.1444e+01, 2.2395e+02, -6.1485e+02, 6.6034e+02, 0.0),
    3: (-2.0727, -2.5907e-01, 8.8575e-01, -1.4312e+01, 6.1302e+01, -1.5018e+02, 1.8188e+02, 0.0),
    4: (-11.106, 4.1189e-02, -1.3765e+00, 7.937e+00, -6.2142e+01, 2.2127e+02, -2.3498e+02, 0.0),
    5: (-1.0, -1.2858e+00, -3.6091e+00, 7.1696e+01, -4.8411e+02, 1.7637e+03, -3.1652e+03, 2.2047e+03),
    6: (-21.186, -1.2675e+00, 1.4213e+00, -9.0384e+00, 5.0259e+01, -7.2004e+01, 2.8704e+00, 1.7348e+01),
    7: (-6.4658, -2.4364e-01, -7.4223e-01, 4.8157e+00, -1.1846e+01, 2.1046e+01, -2.3087e+01, 9.0714e+00),
    8: (-1.4273, 9.3217e-02, -1.0174e+00, 6.7144e+00, -1.1106e+01, 6.5926e+00, 1.9267e+00, -3.6365e+00),
    9: (-1.6985, 3.5563e-01, -2.6745e+00, 7.8254e+00, -1.4362e+01, 1.9872e+01, -1.5376e+01, 4.5947e+00),
    10: (-1.5461, -4.2071e-01, 4.103e-01, -2.7531e-01, 1.1979e-01, -3.9692e-02, 1.2e-02, -2.1554e-03),
    11: (-5.0911, -1.5382e-01, 1.1245e-01, -5.2424e-02, 9.472e-03, 5.0227e-04, -2.508e-04, -8.4759e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9223114B2/embodiment-4")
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
