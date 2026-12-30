"""Zoom lens, 13 elements, 9.1259 to 71.9821 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 30.5474, 9.6562, 5.529842),
    2: (19.917, 12.132, 6.2532, 8.92688),
    3: (30.5474, 1.5, 10.3792, 4.81209),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (69.791, 2.0, 1.81264),  # 1
        (41.0696, 7.8005, 1.57098),
        (-402.1761, 0.1, None),
        (35.8895, 5.3665, 1.57098),
        (119.1882, d5, None),  # 5
        (308.9133, 1.2, 1.73234),
        (11.4798, 4.9238, None),
        (-18.1393, 1.2, 1.51905),
        (34.2351, 0.15, None),
        (23.8419, 2.5, 1.84281),  # 10
        (103.2619, d11, None),
        (INF, 1.0, None),
        (431.8399, 12.5, 1.67279),
        (-50.3196, 0.15, None),
        (18.6805, 9.8589, 1.43985),  # 15
        (847.0418, 3.1334, None),
        (-25.0553, 1.5, 1.85504),
        (-41.4964, d18, None),
        (48.2049, 1.5, 1.81675),
        (19.1868, 1.7705, None),  # 20
        (61.5311, 2.5, 1.67279),
        (-49.596, 0.15, None),
        (17.4781, 12.5, 1.69979),
        (221.9526, 2.0, None),
        (INF, 5.0, 1.51825),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5870231A/embodiment-2")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
