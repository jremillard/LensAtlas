"""Near infrared lens, 4 elements, 28 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 2.2  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    9: (-8.649994,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.1193, 5.0, 1.73339),  # 1
    (INF, 1.3163, None),
    (-43.5132, 2.8056, 1.43501),
    (32.117, 0.0, None),
    (INF, 1.8945, None),  # 5
    (-30.0, 1.6, 1.43501),
    (30.0, 5.4855, None),
    (45.4072, 3.0, 2.26262),
    (-46.2451269198, 23.6181, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6246517B1/table-1")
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
out["ffl"] = None  # this program cannot calculate it
out["entrance_pupil"] = None  # this program cannot calculate it
print(json.dumps(out))
