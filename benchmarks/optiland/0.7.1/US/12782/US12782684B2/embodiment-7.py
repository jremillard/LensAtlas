"""US12782684B2/embodiment-7: telephoto lens, 4 elements, 22.366 mm, f/3.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.366 / 3.92
HALF_FIELD = 9.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (4.389, 2.27, (1.497, 81.6)),
    (373.62, 1.735, None),
    (-11.879, 0.988, (1.615, 26)),
    (7.139, 1.15, None),  # 5
    (-16.901, 0.916, (1.661, 20.4)),
    (-6.454, 0.65, None),
    (-21.86, 0.8, (1.544, 56)),
    (42.575, 5.0, None),
    (INF, 0.21, (1.518, 64.2)),  # 10
    (INF, 5.59, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -6.12e-03, 1.17e-03, -5.02e-04, 2.97e-04, -1.07e-04, 2.01e-05, -1.48e-06, 0.0, 0.0),
    5: (0.0, -6.78e-03, 1.36e-03, -1.17e-03, 8.46e-04, -3.44e-04, 7.05e-05, -5.47e-06, 0.0, 0.0),
    6: (0.0, -2.26e-03, 4.36e-03, -4.53e-03, 2.05e-03, -5.2e-04, 5.74e-05, 0.0, 0.0, 0.0),
    7: (0.0, -4.14e-03, 1.01e-02, -1.43e-02, 1.32e-02, -8.53e-03, 3.62e-03, -9.54e-04, 1.42e-04, -9.02e-06),
    8: (0.0, -1.98e-02, 3.97e-03, -1.91e-03, 3.77e-04, -4.88e-05, 6.38e-06, 0.0, 0.0, 0.0),
    9: (0.0, -1.66e-02, 4.24e-03, -2.2e-03, 7.53e-04, -1.47e-04, 1.25e-05, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782684B2/embodiment-7")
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
# From surface 9, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[8:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
