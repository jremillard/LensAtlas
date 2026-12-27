"""US11243377B2/embodiment-1: miniature camera lens, 5 elements, 3.567 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.567 / 2.04
HALF_FIELD = 38.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.284, None),  # 1: stop
    (1.362, 0.598, (1.5439, 55.95)),
    (8.93, 0.061, None),
    (-33.921, 0.23, (1.6614, 20.41)),
    (4.712, 0.295, None),  # 5
    (5.969, 0.245, (1.6614, 20.41)),
    (5.996, 0.425, None),
    (-9.224, 0.742, (1.5439, 55.95)),
    (-1.456, 0.288, None),
    (2.724, 0.35, (1.5348, 55.69)),  # 10
    (0.869, 0.407, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.398, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.25273, 9.25156e-02, 2.33465e-01, -1.87111e+00, 8.58701e+00, -2.45136e+01, 4.38131e+01, -4.77942e+01, 2.90409e+01, -7.55332e+00),
    3: (-51.1829, -1.03477e-01, 1.52482e-01, 2.99403e-01, -2.58332e+00, 9.60967e+00, -2.30684e+01, 3.3372e+01, -2.63903e+01, 8.75582e+00),
    4: (259.462, -8.23886e-02, 4.34597e-01, -3.0006e-01, -1.08449e+00, 5.90051e+00, -1.58468e+01, 2.49571e+01, -2.12315e+01, 7.51085e+00),
    5: (11.6744, -1.19745e-02, 1.88221e-01, 1.07954e+00, -7.712e+00, 2.72646e+01, -5.90592e+01, 7.92898e+01, -5.99823e+01, 1.96735e+01),
    6: (-83.5151, -2.28897e-01, 1.65661e-01, -1.76343e+00, 8.76639e+00, -2.67375e+01, 4.96918e+01, -5.55761e+01, 3.47874e+01, -9.34049e+00),
    7: (8.99162, -1.96981e-01, -4.55171e-03, -1.18108e-01, 7.97616e-01, -2.44375e+00, 4.19597e+00, -4.1467e+00, 2.28267e+00, -5.35694e-01),
    8: (29.4505, 3.12669e-02, -2.02476e-01, 3.86427e-01, -4.1733e-01, 2.70476e-01, -9.4024e-02, 9.69382e-03, 3.10908e-03, -6.98686e-04),
    9: (-1.58546, -4.86585e-02, 7.06628e-02, -1.00258e-01, 1.04016e-01, -2.03477e-02, -2.66893e-02, 1.75839e-02, -4.12933e-03, 3.51165e-04),
    10: (-64.5644, -5.59339e-01, 4.92446e-01, -2.76405e-01, 1.248e-01, -4.61134e-02, 1.30589e-02, -2.56794e-03, 3.03901e-04, -1.60464e-05),
    11: (-5.99645, -2.45846e-01, 2.05835e-01, -1.19021e-01, 4.77649e-02, -1.33332e-02, 2.52931e-03, -3.12244e-04, 2.28086e-05, -7.52477e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11243377B2/embodiment-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
