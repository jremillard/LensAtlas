"""US12585099B2/table-2: microscope objective, 12 elements, 6.008 mm, f/2.009. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.008 / 2.009
HALF_FIELD = 2.315

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -41.127, None),  # 1: stop
    (-1122.641, 4.125, (1.755, 52.34)),
    (5.017, 0.0, None),
    (5.017, 1.008, (1.9229, 18.9)),
    (7.567, 27.273, None),  # 5
    (44.391, 1.808, (1.5691, 71.3)),
    (-38.067, 0.0, None),
    (-38.067, 1.0, (1.713, 53.83)),
    (18.045, 0.0, None),
    (18.045, 5.912, (1.5503, 75.5)),  # 10
    (-19.506, 4.844, None),
    (61.449, 14.0, (1.437, 95.1)),
    (-32.584, 0.0, None),
    (-32.584, 5.469, (1.7433, 49.24)),
    (24.331, 0.0, None),  # 15
    (24.331, 2.907, (1.437, 95.1)),
    (-59.529, 1.041, None),
    (23.844, 2.424, (1.4378, 94.52)),
    (-21.078, 0.0, None),
    (-21.078, 11.0, (1.8348, 42.73)),  # 20
    (-76.742, 4.028, None),
    (96.931, 2.134, (1.5928, 68.62)),
    (-100.968, 1.28, None),
    (17.073, 4.368, (1.6921, 54.54)),
    (85.232, 14.474, None),  # 25
]

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
    11: 22,
    12: 24,
}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12585099B2/table-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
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
