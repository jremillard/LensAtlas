"""US12782684B2/embodiment-9: telephoto lens, 4 elements, 22.373 mm, f/3.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.373 / 3.92
HALF_FIELD = 9.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (4.2, 2.27, (1.487, 70.4)),
    (2506.644, 1.723, None),
    (-9.109, 0.997, (1.614, 25.9)),
    (7.106, 1.1, None),  # 5
    (-169.209, 0.95, (1.66, 20.4)),
    (-10.05, 0.6, None),
    (30.621, 0.87, (1.544, 56)),
    (11.883, 2.42, None),
    (INF, 0.21, (1.518, 64.2)),  # 10
    (INF, 7.857, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -6.21e-03, 1.2e-03, -4.68e-04, 2.96e-04, -1.09e-04, 2e-05, -1.45e-06, 0.0, 0.0),
    5: (0.0, -7.24e-03, 1.54e-03, -1.16e-03, 8.59e-04, -3.41e-04, 6.66e-05, -5.03e-06, 0.0, 0.0),
    6: (0.0, 1.12e-04, -2.12e-05, -3.96e-04, 1.92e-04, -6.66e-05, 8.84e-06, 0.0, 0.0, 0.0),
    7: (0.0, -2.13e-03, 9.54e-04, -2.09e-04, -5.69e-05, 3.62e-05, -1.55e-05, 4.85e-06, -7.21e-07, 4.1e-08),
    8: (0.0, -1.96e-02, 5.4e-04, 1.29e-03, -8.66e-04, 2.37e-04, -2.3e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.6e-02, 2.12e-03, -6.15e-04, 1.51e-04, -1.62e-05, 4.28e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782684B2/embodiment-9")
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
