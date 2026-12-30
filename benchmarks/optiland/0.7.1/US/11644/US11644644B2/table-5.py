"""Miniature camera lens, 3 elements, 1.788 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.729796

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (9.4709, -0.76398, 19.2, -335.52, 3285.0, -19301.0, 69522.0, -150390.0, 179300.0, -90506.0),
    3: (104.54, -1.0618, 31.596, -616.22, 8053.2, -70927.0, 411190.0, -1490300.0, 3038100.0, -2645000.0),
    5: (-2.5891, -0.22837, 2.65, -62.196, 558.68, -2935.0, 9420.6, -17658.0, 17635.0, -7228.8),
    6: (-2.3986, 0.083305, -10.635, 105.18, -657.44, 2621.6, -6591.0, 10018.0, -8328.9, 2895.5),
    7: (-1.7966, -1.0893, 1.3726, -1.0815, 0.75051, -0.76432, 0.77307, -0.47805, 0.1534, -0.019805),
    8: (-2.8566, -0.66552, 1.0697, -1.3531, 1.3425, -1.0086, 0.53208, -0.1811, 0.035447, -0.0030329),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.368, None),  # 1
    (2.708, 0.317, 1.5444),
    (-6.617, 0.051, None),
    (INF, 0.573, None),  # 4: stop
    (-1.35, 0.524, 1.5444),  # 5
    (-0.567, 0.053, None),
    (0.772, 0.243, 1.64),
    (0.446, 0.619, None),
    (INF, 0.21, 1.5168),
    (INF, 0.238, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11644644B2/table-5")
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
lens = build(ROWS, angle=44.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
