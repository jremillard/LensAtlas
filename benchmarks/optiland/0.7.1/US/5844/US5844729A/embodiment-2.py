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
    (902.61, 11.76, 1.694),  # 1
    (62.22, 60.14, None),
    (212.63, 111.12, 1.6727),
    (-187.6, 6.53, 1.80218),
    (42.56, 42.49, 1.86994),  # 5
    (464.02, 0.65, None),
    (117.6, 29.41, 1.51823),
    (-56.03, 11.11, 1.76684),
    (-189.13, 5.23, None),
    (INF, 20.92, None),  # 10
    (-273.21, 25.82, 1.56384),
    (-46.45, 12.42, 1.80454),
    (-93.09, 0.65, None),
    (-172.81, 21.56, 1.86994),
    (204.97, 35.94, 1.48749),  # 15
    (-104.29, 0.65, None),
    (5450.0, 24.84, 1.62041),
    (-187.93, 246.9, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5844729A/embodiment-2")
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
