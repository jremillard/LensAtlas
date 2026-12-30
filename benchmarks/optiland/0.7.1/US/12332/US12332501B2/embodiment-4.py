"""Headset eyepiece, 6 elements, 15.87 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.79  # no value depends on it

ASPHERES = {  # surface: K
    2: (-9.534987,),
    3: (0.6623671,),
    4: (-1.578825,),
    5: (-38.33472,),
    6: (0.22223,),
    7: (-1.444129,),
    8: (0.3683406,),
    9: (-1559.711,),
    10: (-2.2797,),
    11: (-2.387286,),
    12: (-1.179926,),
    13: (0.08420257,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 13.1, None),  # 1
    (30.68126, 5.935817, 1.788),
    (-28.98167, 2.113071, None),
    (-6.790489, 1.999997, 1.63278),
    (-23.50787, 0.1000008, None),  # 5
    (-49.89426, 4.129826, 1.883),
    (-13.11922, 0.09998696, None),
    (16.51443, 6.476413, 1.80279),
    (112.2519, 0.514182, None),
    (53.70569, 2.000009, 1.66059),  # 10
    (10.55577, 0.6134579, None),
    (14.01979, 2.415996, 1.53498),
    (11.92243, 4.218798, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12332501B2/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
