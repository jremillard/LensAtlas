"""US12560782B2/embodiment-5: wide-angle lens, 7 elements, 4.495 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 4.495 / 1.8
HALF_FIELD = 50.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.1919, 0.6, (1.777, 49.6)),  # 1
    (4.4868, 4.9686, None),
    (-3.5939, 1.668, (1.814, 32)),
    (-7.2852, 0.1, None),
    (7.05, 1.9718, (1.754, 27.7)),  # 5
    (-30.9595, 0.6497, None),
    (-16.0765, 1.6036, (1.609, 57.8)),
    (-9.0919, 0.0, None),
    (INF, 0.3, None),  # 9: stop
    (8.1759, 2.4946, (1.628, 55.5)),  # 10
    (-4.3502, 0.6, (1.769, 25)),
    (11.0043, 0.8, None),
    (14.0791, 1.3776, (1.603, 58.6)),
    (-11.6573, 2.7218, None),
    (INF, 0.4, (1.519, 64.2)),  # 15
    (INF, 0.55, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 3.2946, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.35785, 2.77907e-03, -1.34868e-04, 2.97043e-06, -1.21191e-07),
    4: (-2.56521, 2.4262e-03, -3.0919e-05, -9.42852e-07, 0.0),
    5: (-0.264203, -6.654e-05, 2.68557e-05, -7.20636e-08, 0.0),
    6: (-40.9982, -1.23359e-04, 5.81456e-05, -6.31487e-07, 0.0),
    13: (0.0, 3.10948e-04, 2.69251e-05, 1.21524e-06, 0.0),
    14: (0.0, 1.251e-03, 3.38497e-05, 1.85444e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12560782B2/embodiment-5")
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
