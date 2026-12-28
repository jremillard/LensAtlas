"""US12782684B2/embodiment-10: telephoto lens, 4 elements, 22.363 mm, f/4.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.363 / 4.04
HALF_FIELD = 9.015

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (4.489, 2.298, (1.497, 81.6)),
    (INF, 1.595, None),
    (-18.0, 1.05, (1.615, 26)),
    (5.774, 1.14, None),  # 5
    (16.508, 1.2, (1.661, 20.4)),
    (-22.796, 0.4, None),
    (-19.081, 0.682, (1.544, 56)),
    (68.381, 9.735, None),
    (INF, 0.21, (1.518, 64.2)),  # 10
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -7.21e-03, 1.59e-03, -7.01e-04, 3.2e-04, -9.64e-05, 1.64e-05, -1.17e-06, 0.0, 0.0),
    5: (0.0, -7.67e-03, 2.11e-03, -1.17e-03, 7.36e-04, -3.34e-04, 8.35e-05, -8.33e-06, 0.0, 0.0),
    6: (0.0, 5.9e-03, 6.32e-03, -8.28e-03, 8.02e-03, -5.04e-03, 2.01e-03, -4.94e-04, 6.88e-05, -4.16e-06),
    7: (0.0, -1.06e-03, 1.55e-02, -1.91e-02, 1.75e-02, -1.01e-02, 3.64e-03, -8.05e-04, 1.03e-04, -5.73e-06),
    8: (0.0, -3.42e-02, 1.14e-02, -1.11e-02, 8.73e-03, -4.1e-03, 9.65e-04, -8.62e-05, 0.0, 0.0),
    9: (0.0, -2.43e-02, 3.33e-03, -1.2e-03, 6.98e-04, -3.42e-04, 8.48e-05, -8.17e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782684B2/embodiment-10")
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
