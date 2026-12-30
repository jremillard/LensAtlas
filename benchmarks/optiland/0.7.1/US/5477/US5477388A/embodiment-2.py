"""Wide-angle lens, 12 elements, 100 mm, f/3.5. Optiland 0.7.1.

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

ASPHERES = {  # surface: K
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1141.843, 9.868, 1.77279),  # 1
    (94.601, 85.526, None),
    (590.915, 85.449, 1.61293),
    (-210.851, 71.236, 1.713),
    (-495.018, 1.315, None),  # 5
    (139.541, 9.868, 1.6516),
    (97.296, 23.026, None),
    (176.25, 39.473, 1.62004),
    (-201.482, 84.21, 1.80411),
    (208.521, 1.315, None),  # 10
    (131.381, 13.157, 1.58144),
    (-540.218, 24.342, None),
    (211.677, 19.736, 1.5168),
    (-96.54, 6.578, 1.79631),
    (242.213, 7.894, None),  # 15
    (-3841.914, 4.605, 1.79504),
    (159.372, 34.21, 1.5168),
    (-110.558, 1.315, None),
    (1646.11, 23.026, 1.5168),
    (-172.89, 250.995, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477388A/embodiment-2")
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
