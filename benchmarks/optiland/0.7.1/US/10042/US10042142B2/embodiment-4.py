"""US10042142B2/embodiment-4: miniature camera lens, 3 elements, 6.416 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.416 / 1
HALF_FIELD = 32.501

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.046347377, 8.0, (1.661, 20.4)),  # 1
    (3.535356657, 13.117, None),
    (INF, 0.0, None),  # 3: stop
    (27.0379288, 8.479, (1.565, 58)),
    (-11.37099983, 3.031, None),  # 5
    (5.582541551, 7.396, (1.565, 58)),
    (-8.475880889, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.757, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.4740306, -1.63208e-06, 1.255194e-06, -2.867328e-09, -3.096405e-11),
    2: (-1.388774, 1.71365e-03, 9.695906e-05, -3.764289e-06, 5.979364e-08),
    4: (31.63361, -9.42204e-04, -1.968554e-05, -5.626586e-07, -2.742033e-08),
    5: (1.984431, -1.100055e-03, 4.092379e-05, -1.063916e-06, 1.276217e-08),
    6: (-4.1617, 1.285234e-03, -3.727048e-05, 8.400997e-07, -9.724898e-09),
    7: (-30.871, 2.157359e-03, -9.056699e-05, 1.970224e-06, -2.345972e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10042142B2/embodiment-4")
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
