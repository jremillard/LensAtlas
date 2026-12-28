"""US12782684B2/embodiment-5: telephoto lens, 4 elements, 22.364 mm, f/3.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.364 / 3.92
HALF_FIELD = 9.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (4.252, 2.156, (1.497, 81.6)),
    (77.008, 1.842, None),
    (-7.713, 0.761, (1.614, 25.9)),
    (10.048, 1.2, None),  # 5
    (-22.057, 0.8, (1.661, 20.4)),
    (-7.14, 0.4, None),
    (49.525, 0.73, (1.544, 56)),
    (12.919, 2.42, None),
    (INF, 0.21, (1.518, 64.2)),  # 10
    (INF, 8.79, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -2.73e-03, 1.33e-03, -6.36e-04, 3.27e-04, -1.11e-04, 2.01e-05, -1.46e-06, 0.0, 0.0),
    5: (0.0, -2.28e-03, 1.36e-03, -1.18e-03, 8.58e-04, -3.42e-04, 6.64e-05, -4.86e-06, 0.0, 0.0),
    6: (0.0, 3.19e-03, -4.67e-04, -3.2e-04, 1.58e-04, -6.64e-05, 9.74e-06, 0.0, 0.0, 0.0),
    7: (0.0, -5.46e-04, 9.46e-04, -4.63e-04, -3.22e-05, 3.8e-05, -1.61e-05, 4.85e-06, -7.21e-07, 4.1e-08),
    8: (0.0, -2.52e-02, 1.51e-03, 9.73e-04, -8.37e-04, 2.33e-04, -2.27e-05, 0.0, 0.0, 0.0),
    9: (0.0, -2.12e-02, 3.1e-03, -7.3e-04, 1.48e-04, -1.63e-05, 6.94e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782684B2/embodiment-5")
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
