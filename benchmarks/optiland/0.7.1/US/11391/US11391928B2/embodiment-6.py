"""US11391928B2/embodiment-6: telephoto lens, 6 elements, 26.67 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 26.67 / 3.3
HALF_FIELD = 11.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.694, 2.352, (1.571, 53)),  # 1
    (-28.423, 0.12, None),
    (-110.014, 1.174, (1.7, 16.5)),
    (26.622, 0.08, None),
    (26.992, 1.003, (1.566, 37.4)),  # 5
    (82.5, 0.981, None),
    (-6.802, 0.38, (1.544, 56)),
    (53.961, 0.201, None),
    (-7.798, 0.672, (1.686, 18.4)),
    (-8.022, -0.06, None),  # 10
    (INF, 0.15, None),  # 11: stop
    (4.406, 0.798, (1.544, 56)),
    (5.521, 12.0, None),
    (INF, 0.452, (1.517, 64.2)),
    (INF, 4.763, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.48705, 4.57e-05, -3.3789e-05, 2.8379e-06, -1.4803e-07, 4.5757e-09, -4.1047e-11, 0.0),
    2: (-2.5228, -5.6468e-04, 1.8285e-04, -1.7788e-05, 9.2311e-07, -2.301e-08, 2.1301e-10, 0.0),
    3: (-90.0, -1.0713e-03, 4.3033e-04, -4.9825e-05, 2.9502e-06, -8.8157e-08, 1.0358e-09, 0.0),
    4: (18.907, -2.0082e-03, 9.8238e-04, -1.2502e-04, 6.9518e-06, 3.4366e-09, -1.67e-08, 5.043e-10),
    5: (-90.0, -1.5644e-04, 7.6543e-04, -1.0682e-04, 8.0483e-06, -2.411e-07, -1.5698e-09, 1.0051e-10),
    6: (50.0, 6.4257e-04, -1.1462e-05, 1.2331e-06, -1.5543e-08, -1.2198e-08, -2.1561e-10, 0.0),
    7: (-2.8173, 1.2373e-03, -2.6036e-05, -1.2333e-06, 1.3983e-07, 1.0969e-08, -8.737e-10, 0.0),
    8: (-90.0, 6.3735e-04, 9.7741e-05, -2.6752e-05, 3.5171e-06, -3.5876e-07, 2.131e-08, -5.8913e-10),
    9: (-54.291, -1.1528e-03, 2.9425e-03, -7.0461e-04, 9.6967e-05, -8.0108e-06, 3.6525e-07, -6.7758e-09),
    10: (-46.985, -5.7162e-03, 4.1126e-03, -9.4432e-04, 1.2639e-04, -9.8129e-06, 3.9332e-07, -5.2114e-09),
    12: (-7.0818, -1.9346e-03, 1.3201e-03, -4.8634e-04, 7.8805e-05, -7.8585e-06, 4.4669e-07, -1.0892e-08),
    13: (-5.5793, -1.1706e-04, -2.3689e-04, 8.1607e-05, -2.7504e-05, 3.8389e-06, -2.4988e-07, 6.4297e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11391928B2/embodiment-6")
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
