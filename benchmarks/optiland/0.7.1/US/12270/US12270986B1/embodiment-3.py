"""Eyepiece, 7 elements, 15.88 mm. Optiland 0.7.1.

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
    2: (-4.807878,),
    3: (238.1653,),
    4: (204.8622,),
    5: (-3.963813,),
    6: (-530.5521,),
    7: (-210.7031,),
    8: (598.411,),
    9: (-1.21986,),
    10: (37.82796,),
    11: (-54.86337,),
    12: (-598.3214,),
    13: (-1.405585,),
    14: (-1.416162,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 4.899303, 1.820795),  # 1
    (-12.37536, 0.1, None),
    (-1692.465, 5.481465, 1.755002),
    (-227.6345, 2.728731, None),
    (-6.814918, 1.87498, 1.808108),  # 5
    (3061.788, 0.4545765, None),
    (-131.2307, 1.687002, 1.632785),
    (357.9415, 0.4729375, None),
    (20.37012, 6.771602, 1.816001),
    (-100.9181, 0.450262, None),  # 10
    (25.46325, 1.986726, 1.900696),
    (55.00985, 0.5003313, None),
    (8.701926, 6.266303, 1.772501),
    (12.94807, 2.968033, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12270986B1/embodiment-3")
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
