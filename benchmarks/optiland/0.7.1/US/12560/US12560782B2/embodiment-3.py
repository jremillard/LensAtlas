"""US12560782B2/embodiment-3: wide-angle lens, 7 elements, 4.503 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 4.503 / 1.8
HALF_FIELD = 50.295

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.1884, 0.65, (1.777, 49.6)),  # 1
    (4.5162, 5.1326, None),
    (-3.2754, 1.4695, (1.722, 30.7)),
    (-6.1331, 0.1, None),
    (6.9693, 2.5463, (1.699, 27.9)),  # 5
    (-28.5661, 0.5409, None),
    (-19.2482, 0.8799, (1.559, 65.5)),
    (-10.0461, 0.0, None),
    (INF, 0.3, None),  # 9: stop
    (8.7504, 2.8431, (1.609, 57.8)),  # 10
    (-4.4919, 0.65, (1.753, 26.1)),
    (7.6962, 0.1, None),
    (9.9616, 1.5838, (1.648, 53.5)),
    (-9.5299, 2.7218, None),
    (INF, 0.4, (1.519, 64.2)),  # 15
    (INF, 0.55, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 3.6292, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.37253, 2.81547e-03, -1.273e-04, 1.4053e-06, -7.30335e-08),
    4: (-2.5716, 2.461e-03, -2.23332e-05, -1.41928e-06, 0.0),
    5: (-0.268985, -6.51837e-05, 2.7552e-05, -3.23353e-07, 0.0),
    6: (-55.8542, -8.20675e-05, 5.79077e-05, -7.82116e-07, 0.0),
    13: (0.0, 3.68914e-04, 3.20447e-05, -1.32687e-07, 0.0),
    14: (0.0, 1.04387e-03, 3.14249e-05, 1.64455e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12560782B2/embodiment-3")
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
