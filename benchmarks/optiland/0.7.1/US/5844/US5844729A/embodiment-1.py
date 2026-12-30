"""Wide-angle lens, 11 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    2: (-0.95,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (846.8, 11.76, 1.694),  # 1
    (63.55, 58.81, None),
    (247.79, 112.4, 1.6727),
    (-292.35, 6.53, 1.80411),
    (42.28, 42.78, 1.86994),  # 5
    (444.36, 0.65, None),
    (113.81, 29.41, 1.51823),
    (-55.19, 10.46, 1.76684),
    (-185.64, 5.88, None),
    (INF, 20.58, None),  # 10
    (-218.92, 25.48, 1.56384),
    (-48.4, 11.77, 1.86994),
    (-91.07, 0.65, None),
    (-223.47, 21.56, 1.86994),
    (188.25, 35.94, 1.48749),  # 15
    (-106.17, 0.65, None),
    (INF, 24.83, 1.62041),
    (-194.4, 247.1, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5844729A/embodiment-1")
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
