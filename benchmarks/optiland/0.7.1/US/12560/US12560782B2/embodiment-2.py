"""US12560782B2/embodiment-2: wide-angle lens, 7 elements, 4.562 mm, f/1.8714. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 4.562 / 1.8714
HALF_FIELD = 50.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.2208, 0.6, (1.777, 49.6)),  # 1
    (4.6587, 4.8374, None),
    (-2.9907, 1.3789, (1.586, 34.7)),
    (-5.2871, 0.1, None),
    (6.7569, 2.6405, (1.608, 28)),  # 5
    (-29.259, 0.6275, None),
    (-18.2154, 1.015, (1.535, 66)),
    (-10.2202, 0.0, None),
    (INF, 0.3, None),  # 9: stop
    (7.2801, 2.4907, (1.606, 61.3)),  # 10
    (-6.0, 0.6, (1.762, 27.6)),
    (6.0978, 0.1, None),
    (7.0663, 1.9275, (1.623, 60.3)),
    (-10.4315, 2.7218, None),
    (INF, 0.4, (1.519, 64.2)),  # 15
    (INF, 0.55, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 3.8082, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.34648, 2.77606e-03, -1.20855e-04, 2.09243e-07, 0.0),
    4: (-2.44187, 2.42651e-03, -2.0045e-05, -1.37096e-06, 0.0),
    5: (-0.242564, -5.40172e-05, 2.86947e-05, 1.94235e-07, 0.0),
    6: (-78.0509, -9.03204e-05, 6.4223e-05, -5.88885e-08, 0.0),
    13: (0.0, 3.37739e-04, 2.8934e-05, -9.00864e-07, 3.40525e-08),
    14: (0.0, 1.09522e-03, 3.44935e-05, -3.86445e-08, 4.16807e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12560782B2/embodiment-2")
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
