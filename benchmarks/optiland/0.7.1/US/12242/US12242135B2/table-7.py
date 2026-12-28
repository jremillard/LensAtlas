"""US12242135B2/table-7: camera lens, 6 elements, 10.457 mm, f/1.6188. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 10.457 / 1.6188
HALF_FIELD = 29.235

ROWS = [  # radius, thickness, (index, Abbe number)
    (-73.506, 1.0, (1.777, 49.6)),  # 1
    (17.566, 2.455, None),
    (-7.097, 2.599, (1.748, 44.9)),
    (-7.661, 2.36, None),
    (INF, 0.959, None),  # 5: stop
    (26.611, 2.865, (1.725, 50.5)),
    (-13.63, 0.13, None),
    (13.0, 4.095, (1.701, 55)),
    (-15.026, 0.5, (1.779, 24.7)),
    (10.45, 1.845, None),  # 10
    (-17.178, 2.364, (1.758, 52.4)),
    (-11.803, 2.722, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.55, None),
    (INF, 0.4, (1.519, 64.2)),  # 15
    (INF, 5.256, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.00783667, -2.90564e-04, 2.16128e-05, 2.54554e-07, -1.10355e-08),
    4: (-0.130191, 2.3595e-04, 8.82309e-06, 1.65942e-07, -5.04862e-09),
    11: (7.89275, 9.08003e-04, 9.36894e-06, -4.42549e-08, -2.56948e-09),
    12: (2.96276, 9.33734e-04, 1.23129e-05, 1.69766e-07, 7.21125e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12242135B2/table-7")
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
