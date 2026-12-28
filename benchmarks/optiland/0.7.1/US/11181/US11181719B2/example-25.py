"""US11181719B2/example-25: miniature camera lens, 7 elements, 4.302 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 4.302 / 1.95
HALF_FIELD = 40.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.76028791, 0.6171815, (1.546, 56.114)),  # 1
    (14.12333348, 0.025, None),
    (5.834118934, 0.23, (1.667, 20.353)),
    (3.122671446, 0.3733379, None),  # 4: stop
    (-49.94173366, 0.3798697, (1.546, 56.114)),  # 5
    (-15.18699611, 0.1809039, None),
    (23.36800299, 0.3031664, (1.667, 20.353)),
    (12.20982926, 0.3354305, None),
    (-4.394771982, 0.4728905, (1.546, 56.114)),
    (-1.598299305, 0.025, None),  # 10
    (-6.081499124, 0.5446656, (1.546, 56.114)),
    (-3.014533539, 0.2724323, None),
    (-6.149442968, 0.42237, (1.546, 56.114)),
    (1.636694252, 0.1933361, None),
    (INF, 0.21, (1.518, 64.197)),  # 15
    (INF, 0.6544156, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0054, 2.246e-02, 2.216e-02, -6.96e-02, 1.6036e-01, -2.238e-01, 1.8065e-01, -7.91e-02, 1.412e-02, 0.0),
    2: (-1.5097, -1.275e-01, 3.975e-01, -6.982e-01, 6.8012e-01, -3.22e-01, 2.875e-02, 2.904e-02, -7.6e-03, 0.0),
    3: (6.02943, -1.63e-01, 4.5041e-01, -8.514e-01, 1.05249e+00, -8.203e-01, 4.2351e-01, -1.38e-01, 2.13e-02, 0.0),
    4: (-0.8846, -4.49e-02, 3.929e-02, 1.5739e-01, -6.934e-01, 1.31707e+00, -1.3069e+00, 6.7995e-01, -1.43e-01, 0.0),
    5: (0.0, -5.13e-02, -1.93e-02, -1.6e-02, 4.29e-03, 3.41e-03, -1.55e-02, 3.192e-02, -1.28e-02, 0.0),
    6: (0.0, -1.089e-01, -5.69e-02, 3.5761e-01, -9.255e-01, 1.19468e+00, -8.604e-01, 3.3221e-01, -5.47e-02, 0.0),
    7: (-7.5, -2.139e-01, -1.07e-02, 1.7878e-01, -1.827e-01, -1.159e-01, 3.046e-01, -1.897e-01, 4.049e-02, 0.0),
    8: (-43.341, -1.402e-01, -6.1e-02, 2.777e-01, -4.123e-01, 3.523e-01, -1.857e-01, 5.641e-02, -7.1e-03, 0.0),
    9: (-35.081, -6.02e-02, 7.357e-02, -1.046e-01, 1.0843e-01, -7.26e-02, 2.553e-02, -4.1e-03, 2.2e-04, 0.0),
    10: (-1.5734, 1.6205e-01, -2.197e-01, 1.8955e-01, -1.07e-01, 3.959e-02, -9.1e-03, 1.13e-03, -6e-05, 0.0),
    11: (0.51533, 2.1373e-01, -3.167e-01, 2.3989e-01, -1.217e-01, 3.837e-02, -6.9e-03, 6.6e-04, -3e-05, 0.0),
    12: (-1.1466, 1.9671e-01, -2.565e-01, 1.5417e-01, -5.32e-02, 1.146e-02, -1.5e-03, 1.2e-04, -4e-06, 0.0),
    13: (-0.9056, -7.7e-03, -2.094e-01, 1.8829e-01, -7.49e-02, 1.671e-02, -2.2e-03, 1.5e-04, -5e-06, 0.0),
    14: (-1.2797, -2.192e-01, 1.0065e-01, -3.38e-02, 8.78e-03, -1.8e-03, 2.6e-04, -2e-05, 1.3e-06, -3e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11181719B2/example-25")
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
