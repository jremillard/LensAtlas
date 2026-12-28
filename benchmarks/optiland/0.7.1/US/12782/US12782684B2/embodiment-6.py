"""US12782684B2/embodiment-6: telephoto lens, 4 elements, 22.363 mm, f/3.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.363 / 3.92
HALF_FIELD = 9.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (4.359, 2.27, (1.497, 81.6)),
    (260.033, 1.723, None),
    (-12.128, 0.997, (1.614, 25.9)),
    (7.038, 1.1, None),  # 5
    (-20.183, 0.95, (1.661, 20.4)),
    (-6.962, 0.6, None),
    (-18.758, 0.87, (1.544, 56)),
    (73.509, 2.42, None),
    (INF, 0.21, (1.518, 64.2)),  # 10
    (INF, 8.17, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -6.28e-03, 1.16e-03, -4.79e-04, 2.96e-04, -1.08e-04, 2.01e-05, -1.46e-06, 0.0, 0.0),
    5: (0.0, -7.15e-03, 1.47e-03, -1.15e-03, 8.62e-04, -3.42e-04, 6.64e-05, -4.86e-06, 0.0, 0.0),
    6: (0.0, -1.23e-04, 1.85e-04, -3.72e-04, 1.89e-04, -6.64e-05, 9.74e-06, 0.0, 0.0, 0.0),
    7: (0.0, -2.15e-03, 8.24e-04, -2.27e-04, -5.01e-05, 3.8e-05, -1.61e-05, 4.85e-06, -7.21e-07, 4.1e-08),
    8: (0.0, -2.02e-02, 2.59e-04, 1.26e-03, -8.82e-04, 2.33e-04, -2.27e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.57e-02, 2.25e-03, -6.55e-04, 1.42e-04, -1.63e-05, 6.94e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782684B2/embodiment-6")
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
