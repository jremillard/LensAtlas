"""Camera lens for visible and infrared light, 6 elements, 3.97731 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 2.20962

ROWS = [  # radius, thickness, index
    (12.18357163, 2.0, 2.002),  # 1
    (3.484707507, 3.494, None),
    (708.6396095, 6.421, 2.002),
    (-85.99235034, 0.2, None),
    (INF, 0.316, None),  # 5
    (-30.86236047, 3.07, 1.497),
    (-6.871888888, 0.2, None),
    (24.4653824, 3.623, 1.497),
    (-13.47371476, 0.2, None),
    (11.67742237, 3.812, 1.806),  # 10
    (-67.22912907, 0.855, None),
    (-17.27056372, 8.61, 2.002),
    (-50.79940648, 0.2, None),
    (INF, 1.2, 1.517),
    (INF, 0.803, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10746973B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=80.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
