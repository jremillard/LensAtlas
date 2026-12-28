"""US12242135B2/table-9: camera lens, 6 elements, 10.603 mm, f/1.7998. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 10.603 / 1.7998
HALF_FIELD = 28.665

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.0, 2.669, (1.776, 49.6)),  # 1
    (16.155, 1.139, None),
    (-20.453, 0.75, (1.593, 42.8)),
    (6.0, 3.94, None),
    (INF, 0.625, None),  # 5: stop
    (12.275, 1.676, (1.823, 43)),
    (-29.631, 1.733, None),
    (10.154, 3.788, (1.751, 46.2)),
    (-6.338, 0.75, (1.792, 24.2)),
    (22.46, 4.33, None),  # 10
    (18.087, 2.45, (1.585, 61)),
    (29.05, 0.52, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.562, None),
    (INF, 0.4, (1.519, 64.2)),  # 15
    (INF, 1.178, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (9.86586, 2.79998e-04, 1.76888e-07, 1.16564e-07, 0.0, 0.0),
    4: (-1.1536, 5.30376e-04, -1.39688e-06, 1.37576e-07, 0.0, 0.0),
    11: (0.0, -2.77754e-03, -1.44029e-04, -9.73554e-07, 4.92115e-07, -7.3214e-08),
    12: (16.8552, -2.30918e-03, -1.18256e-04, 3.79047e-06, -1.0365e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12242135B2/table-9")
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
