"""Wide-angle lens, 5 elements, 2.135 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.948889

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (15.679, 0.33535, -0.35255, 0.42214, -0.33824, 0.064943, 0.16835, -0.17693, 0.071664, -0.010886),
    3: (-62.628, 0.33991, 0.94364, -8.042, 32.372, -79.036, 120.92, -112.47, 57.58, -12.374),
    5: (-9.4953, 0.26528, -6.8222, 98.712, -877.13, 4864.4, -16942.0, 35847.0, -41992.0, 20852.0),
    6: (15.231, -0.087533, -2.8214, 27.033, -148.75, 501.65, -1069.6, 1404.2, -1036.9, 329.33),
    7: (-60.16, 0.049281, -1.8583, 5.2057, -7.4473, 3.6254, -0.58858, 6.437, -9.7696, 4.0536),
    8: (-21.524, 0.30462, -2.305, 6.7327, -11.948, 13.953, -11.075, 5.9194, -1.9318, 0.28498),
    9: (11.382, 0.38403, -1.1277, 1.7069, -0.78527, -1.0747, 1.7822, -1.0728, 0.29916, -0.032105),
    10: (-1.9436, -0.012917, -0.11493, 0.0086616, 0.51052, -1.097, 1.1101, -0.59324, 0.16028, -0.017178),
    11: (-51.85, 0.03278, -0.66413, 1.3357, -1.5885, 1.1985, -0.57937, 0.17301, -0.028809, 0.0020311),
    12: (-3.3147, -0.2474, 0.22304, -0.14496, 0.064757, -0.019743, 0.0040088, -0.00051672, 3.8113e-05, -1.2198e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.923, None),  # 1
    (-6.27, 0.327, 1.5444),
    (10.435, 0.596, None),
    (INF, 0.013, None),  # 4: stop
    (3.197, 0.651, 1.5444),  # 5
    (-4.346, 0.174, None),
    (2.65, 0.231, 1.661),
    (2.459, 0.133, None),
    (-7.36, 1.08, 1.5444),
    (-0.947, 0.097, None),  # 10
    (2.873, 0.717, 1.6701),
    (0.929, 0.488, None),
    (INF, 0.21, 1.5168),
    (INF, 0.396, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11803033B2/embodiment-1")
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
lens = build(ROWS, angle=59.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
