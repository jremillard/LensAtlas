"""US12560782B2/embodiment-1: wide-angle lens, 7 elements, 4.53 mm, f/1.8718. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 4.53 / 1.8718
HALF_FIELD = 50.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.2287, 0.6, (1.777, 49.6)),  # 1
    (4.5548, 4.9502, None),
    (-3.3431, 1.6907, (1.601, 30.4)),
    (-6.6665, 0.1, None),
    (6.2933, 2.1939, (1.618, 26.3)),  # 5
    (-36.9517, 0.1906, None),
    (-24.3693, 1.3176, (1.623, 60.3)),
    (-12.5741, 0.0, None),
    (INF, 0.3, None),  # 9: stop
    (8.2508, 2.8899, (1.618, 60.6)),  # 10
    (-3.99, 0.6, (1.749, 28.1)),
    (6.6444, 0.1, None),
    (7.7338, 1.6902, (1.65, 55.5)),
    (-10.2819, 2.7218, None),
    (INF, 0.4, (1.519, 64.2)),  # 15
    (INF, 0.55, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 3.8036, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.26022, 2.59351e-03, -1.10782e-04, 5.54083e-07, 0.0),
    4: (-2.71647, 2.46173e-03, -2.47393e-05, -6.16987e-07, 0.0),
    5: (-0.204937, -1.65008e-05, 2.58956e-05, 7.87004e-08, 0.0),
    6: (-58.7526, -1.57045e-04, 6.35081e-05, -1.02142e-06, 0.0),
    13: (0.0, 2.44654e-04, 2.80354e-05, -7.33986e-07, 4.00308e-08),
    14: (0.0, 1.10893e-03, 3.28342e-05, 2.71772e-07, 4.64438e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12560782B2/embodiment-1")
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
# From surface 14, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
