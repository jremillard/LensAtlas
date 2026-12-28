"""US12585099B2/table-1: microscope objective, 12 elements, 4.01 mm, f/0.909. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.01 / 0.909
HALF_FIELD = 3.435

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -44.73, None),  # 1: stop
    (-25.439, 1.04, (1.755, 52.34)),
    (4.81, 0.0, None),
    (4.81, 2.72, (1.9229, 18.9)),
    (6.69, 19.5, None),  # 5
    (49.28, 8.22, (1.5691, 71.3)),
    (-17.21, 0.0, None),
    (-17.21, 1.0, (1.713, 53.83)),
    (28.9, 0.0, None),
    (28.9, 12.25, (1.5503, 75.5)),  # 10
    (-20.08, 0.29, None),
    (73.26, 8.47, (1.437, 95.1)),
    (-27.716, 0.0, None),
    (-27.716, 1.0, (1.7433, 49.24)),
    (28.9, 0.0, None),  # 15
    (28.9, 6.92, (1.437, 95.1)),
    (-39.7, 0.18, None),
    (32.52, 8.54, (1.4378, 94.52)),
    (-27.716, 0.0, None),
    (-27.716, 1.46, (1.8348, 42.73)),  # 20
    (-86.27, 0.72, None),
    (32.52, 4.93, (1.5928, 68.62)),
    (389.22, 0.2, None),
    (18.189, 5.83, (1.6921, 54.54)),
    (49.28, 15.303, None),  # 25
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
    lens = Optic("US12585099B2/table-1")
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
