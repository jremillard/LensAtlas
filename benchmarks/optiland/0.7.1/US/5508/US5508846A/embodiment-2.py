"""Night vision objective, 60 degrees, F/1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.72127  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    2: (-1.62675,),
    4: (2.062159,),
    14: (6.855833,),
    15: (-0.474816,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-25.8581, 5.5, 1.687598),  # 1
    (-25.83764, 0.1, None),
    (16.9671, 2.0166, 1.725042),
    (19.29467, 3.0697, None),
    (INF, 0.1, None),  # 5
    (1241.4592, 1.4, 1.727984),
    (16.1366, 6.1723, 1.778378),
    (-34.7865, 0.1, None),
    (36.8618, 7.6698, 1.712596),
    (-21.258, 0.1, None),  # 10
    (-36.045, 1.4348, 1.72724),
    (24.699, 0.9369, None),
    (52.1087, 6.8612, 1.712596),
    (-35.86489, 2.8223, None),
    (-10.5141, 1.4, 1.662426),  # 15
    (-158.2766, 1.0, None),
    (INF, 4.5, 1.483772),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5508846A/embodiment-2")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
