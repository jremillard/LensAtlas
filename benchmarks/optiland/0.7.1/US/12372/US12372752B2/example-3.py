"""US12372752B2/example-3: camera lens, 6 elements, 12.61 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 12.61 / 2.88
HALF_FIELD = 32.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.861, 1.0, (1.72916, 54.7)),  # 1
    (8.926, 1.09, None),
    (INF, 0.55, None),  # 3: stop
    (7.814, 0.81, (2.001, 29.1)),
    (-255.281, 0.1, None),  # 5
    (-61.921, 0.4, (1.92286, 20.9)),
    (6.728, 1.52, None),
    (-10.405, 0.8, (1.6804, 18.1)),
    (-18.578, 0.69, None),
    (-7.505, 1.28, (1.6356, 23.9)),  # 10
    (-5.889, 0.12, None),
    (7.492, 1.9, (1.5439, 56)),
    (7.255, 4.187313, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -1.16579e-02, 9.234e-04, -1.96407e-04, 3.26667e-05, -5.02605e-06, 0.0),
    9: (0.0, -1.19318e-02, 7.01526e-04, 7.06491e-05, -1.24604e-05, 5.15017e-07, 0.0),
    10: (0.0, -2.01834e-04, -1.54371e-04, 3.25581e-05, -1.09711e-06, -2.61832e-09, 0.0),
    11: (0.0, 1.50168e-03, -3.40868e-05, -1.74033e-05, 1.74869e-06, -4.27577e-08, 0.0),
    12: (0.0, -6.28654e-03, 7.04829e-05, 1.06047e-05, -5.31978e-07, 9.95925e-09, -6.85704e-11),
    13: (0.0, -6.57786e-03, 2.21104e-04, -7.14307e-06, 1.69631e-07, -2.34045e-09, 1.30153e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372752B2/example-3")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
