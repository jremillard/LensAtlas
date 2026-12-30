"""Wide endoscope objective F/3.714 with an aspheric surface in front. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K
    4: (-5.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.8648, 0.4533, 1.883),  # 1
    (1.712, 0.5359, None),
    (-261.1516, 0.4946, 1.49109),
    (1.2965, 2.2278, None),
    (15.9398, 0.8254, 1.80518),  # 5
    (-2.5723, 0.3875, 1.56873),
    (-138.3595, 0.2887, None),
    (INF, 0.0495, None),
    (-5.7387, 1.0717, 1.58913),
    (-1.0684, 1.0305, 1.66998),  # 10
    (-3.7527, 1.3339, None),
    (35.2935, 0.9481, 1.8061),
    (-4.3149, 0.1237, None),
    (3.507, 1.5664, 1.60311),
    (-3.507, 0.4946, 1.80518),  # 15
    (5.8277, 2.0544, None),
    (INF, 0.5771, 1.56384),
    (INF, -0.0250856, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662725A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
