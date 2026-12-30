"""Wide-angle lens, 12 elements, 100 mm, f/3.5. Optiland 0.7.1.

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
    (981.73, 11.76, 1.694),  # 1
    (61.66, 60.13, None),
    (208.92, 124.19, 1.6727),
    (-186.82, 6.53, 1.84042),
    (42.28, 37.9, 1.86994),  # 5
    (38376.0, 0.65, None),
    (139.32, 37.52, 1.5168),
    (-70.18, 6.54, 1.78791),
    (-288.2, 3.27, None),
    (INF, 22.34, None),  # 10
    (-126.04, 26.04, 1.5168),
    (-46.85, 5.23, 1.80411),
    (-76.22, 0.65, None),
    (4366.4, 21.57, 1.56384),
    (-131.52, 5.23, 1.86994),  # 15
    (192.24, 35.95, 1.4645),
    (-106.6, 0.65, None),
    (INF, 24.84, 1.56384),
    (-198.5, 245.884087, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5844729A/embodiment-3")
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
