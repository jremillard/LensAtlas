"""Zoom lens, 15 elements, 86.5 to 250 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d27
    1: (1.74, 44.22, 14.46, 58.465841),
    2: (31.76, 27.07, 1.59, 58.461413),
    3: (47.53, 1.03, 11.86, 58.456717),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (138.961, 6.25, 1.48749),  # 1
        (-306.308, 0.58, None),
        (122.382, 5.78, 1.62299),
        (-221.461, 2.4, 1.78472),
        (504.707, d5, None),  # 5
        (-738.315, 1.7, 1.56873),
        (75.815, 1.5, None),
        (718.424, 4.0, 1.7618),
        (-52.778, 1.5, 1.62299),
        (67.332, 4.5, None),  # 10
        (-46.001, 1.7, 1.56384),
        (-253.441, d12, None),
        (177.012, 5.5, 1.618),
        (-35.277, 1.5, 1.72342),
        (-87.628, d15, None),  # 15
        (39.044, 5.67, 1.49831),
        (-1006.691, 0.6, None),
        (32.847, 8.61, 1.54739),
        (-115.909, 0.91, None),
        (-107.102, 2.52, 1.8061),  # 20
        (26.393, 39.0, None),
        (101.736, 7.17, 1.59551),
        (-38.824, 1.5, None),
        (-36.459, 2.0, 1.72),
        (68.595, 3.5, None),  # 25
        (72.873, 5.61, 1.55671),
        (-115.433, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025167A/embodiment-1")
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
