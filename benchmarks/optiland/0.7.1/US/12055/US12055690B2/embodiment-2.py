"""US12055690B2/embodiment-2: miniature camera lens, 6 elements, 3.38 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.38 / 2.75
HALF_FIELD = 37.995

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.04, None),  # 1: stop
    (2.806, 1.2, (1.5496, 45.59)),
    (-1.708, 0.05, None),
    (-2.414, 0.3, (1.6278, 23.49)),
    (4.564, 0.24, None),  # 5
    (4.812, 0.3, (1.6713, 19.24)),
    (57.397, 0.154, None),
    (-2.029, 0.58, (1.5954, 29.47)),
    (-2.479, 0.209, None),
    (1.875, 0.348, (1.5443, 48.92)),  # 10
    (-34.218, 0.21, None),
    (1.281, 0.3, (1.6713, 19.24)),
    (0.685, 0.342, None),
    (INF, 0.21, (1.5163, 64.14)),
    (INF, 0.61, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -2.2405e-02, 4.8926e-02, -8.2425e-01, 7.5564e+00, -4.7745e+01, 1.9825e+02, -5.1169e+02, 7.3703e+02, -4.4989e+02),
    3: (0.0, 5.7106e-02, 5.2334e-01, -6.9739e+00, 3.2472e+01, -8.7179e+01, 1.4379e+02, -1.4407e+02, 8.0514e+01, -1.9174e+01),
    4: (0.0, -1.4477e-02, 7.5845e-01, -8.141e+00, 3.4638e+01, -8.7291e+01, 1.3637e+02, -1.3016e+02, 6.922e+01, -1.5495e+01),
    5: (0.0, -8.8796e-02, 1.0868e-01, -6.849e-01, 1.4758e+00, -2.1093e+00, 1.8587e+00, -1.1526e+00, 5.1708e-01, -1.1163e-01),
    6: (0.0, 1.2899e-01, -1.4069e+00, 4.0103e+00, -8.1973e+00, 1.1483e+01, -1.1082e+01, 6.7229e+00, -2.131e+00, 2.423e-01),
    7: (0.0, 5.3782e-01, -1.9063e+00, 3.33e+00, -3.9306e+00, 2.9961e+00, -1.4049e+00, 4.1034e-01, -8.3941e-02, 1.136e-02),
    8: (0.0, 4.5299e-01, -5.5031e-01, -3.5613e-01, 1.848e+00, -2.7435e+00, 2.6294e+00, -1.6905e+00, 6.2809e-01, -9.8789e-02),
    9: (0.0, -3.1105e-01, 7.151e-01, -1.6733e+00, 2.9788e+00, -3.8486e+00, 3.4199e+00, -1.8993e+00, 5.8194e-01, -7.4495e-02),
    10: (0.0, 1.06e-01, -2.4267e-01, 2.2448e-03, 1.6947e-01, -1.5479e-01, 6.7317e-02, -1.543e-02, 1.7384e-03, -7.263e-05),
    11: (0.0, 8.8176e-01, -1.6062e+00, 1.6651e+00, -1.1741e+00, 5.7579e-01, -1.9332e-01, 4.2237e-02, -5.3437e-03, 2.9373e-04),
    12: (-2.1697, -3.2503e-01, -4.5805e-02, 2.4218e-01, -1.6619e-01, 5.5056e-02, -9.7218e-03, 8.5474e-04, -2.3467e-05, -1.1145e-06),
    13: (-3.1761, -2.9734e-01, 2.1931e-01, -1.0354e-01, 3.1328e-02, -5.0309e-03, 2.2576e-05, 1.4e-04, -2.1908e-05, 1.1041e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12055690B2/embodiment-2")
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
