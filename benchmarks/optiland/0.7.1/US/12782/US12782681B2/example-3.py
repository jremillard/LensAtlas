"""US12782681B2/example-3: wide-angle lens, 6 elements, 2.94 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.94 / 2.57
HALF_FIELD = 52.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.428, 0.5, (1.53504, 55.7)),  # 1
    (-6.165, 0.63, None),
    (INF, 0.15, None),  # 3: stop
    (-7.628, 1.07, (1.53504, 55.7)),
    (-1.815, -0.08, None),  # 5
    (INF, 0.18, None),
    (7.545, 1.25, (1.53504, 55.7)),
    (-2.571, 0.27, None),
    (-1.727, 0.4, (1.6707, 19.3)),
    (-5.353, 0.17, None),  # 10
    (2.612, 0.65, (1.53496, 55.8)),
    (2.704, 0.28, None),
    (1.75, 0.6, (1.6252, 25.4)),
    (1.626, 0.52, None),
    (INF, 0.5, (1.51633, 64.1)),  # 15
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.0, 6.03286e-02, -1.75332e-02, 3.69655e-03, -4.24181e-04, 2.00824e-05),
    2: (0.0, 1.54097e-01, -3.00773e-02, -3.29964e-03, 9.9922e-03, -1.95079e-03),
    4: (0.0, -5.7351e-02, -1.43112e-02, -3.70522e-02, 0.0, 0.0),
    5: (0.0, -6.58922e-03, -2.69578e-02, 1.03067e-02, 0.0, 0.0),
    7: (0.0, 1.85376e-02, -2.89351e-02, 1.98658e-02, -3.56162e-03, 0.0),
    8: (0.0, -5.62447e-02, 3.67543e-02, -1.44583e-02, 3.60593e-03, 0.0),
    9: (0.0, -4.12051e-02, 1.08458e-01, -3.95017e-02, 5.66188e-03, 0.0),
    10: (0.0, -6.1566e-02, 6.82598e-02, -1.82649e-02, 1.61523e-03, 0.0),
    11: (0.0, -6.15071e-02, 5.55664e-03, -7.48021e-04, 0.0, 0.0),
    12: (0.0, -4.30437e-02, -1.47047e-03, -1.26674e-08, 0.0, 0.0),
    13: (-2.66556, -8.92747e-02, 9.67091e-03, -1.97026e-04, 4.59495e-06, -1.29352e-06),
    14: (-1.212, -9.83604e-02, 1.78466e-02, -1.72373e-03, 8.43631e-05, -1.71442e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782681B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
