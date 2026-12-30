"""Miniature camera lens, 3 elements, 1.751 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.723554

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-22.34, 0.3004, -3.1452, 21.153, -146.23, 649.49, -1602.6, 1619.8, 0.0, 0.0),
    3: (14.656, -0.19037, -7.3486, 117.77, -1066.3, 5881.7, -19989.0, 32547.0, 0.0, 0.0),
    5: (-1.2769, -2.8279, 50.599, -908.17, 10398.0, -77977.0, 380830.0, -1134400.0, 1842500.0, -1240400.0),
    6: (-10.094, -7.9762, 90.252, -892.93, 6182.2, -28427.0, 83580.0, -147330.0, 139300.0, -53383.0),
    7: (-6.0898, -0.13695, -3.1551, 12.645, -26.083, 33.43, -27.349, 13.885, -3.9882, 0.49544),
    8: (-2.0213, -0.85511, 0.50741, 1.2697, -3.7611, 4.7684, -3.5119, 1.5478, -0.37947, 0.039889),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.34, None),  # 1
    (1.738, 0.326, 1.5444),
    (-6.194, 0.014, None),
    (INF, 0.398, None),  # 4: stop
    (-0.909, 0.276, 1.5444),  # 5
    (-2.567, 0.149, None),
    (0.464, 0.365, 1.5444),
    (0.672, 0.95, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11573399B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=44.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
