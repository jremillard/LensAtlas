"""Wide-angle lens, 4 elements, 2.13 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.528326

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.1958, 0.063257, -0.026301, 0.0067312, -0.00093218, 5.2983e-05, 0.0),
    2: (-26.8144, 0.040653, -0.029695, 0.01273, -0.0030652, 0.00037728, -1.7992e-05),
    4: (20.3667, -0.084259, -0.45761, 1.8444, -4.1777, 4.8146, -2.2954),
    5: (0.0, 0.041887, -0.22822, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.42477, -0.6017, 0.63585, -0.49393, 0.20314, -0.03135),
    7: (-2.1632, 0.13979, -0.37441, 0.51673, -0.32174, 0.094214, -0.010195),
    8: (-1.8868, -0.31395, 0.134, -0.054149, 0.018009, -0.0030483, 0.00018764),
    9: (-3.0908, -0.16191, 0.063041, -0.018531, 0.0033692, -0.00037879, 2.44e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.2344, 0.5077, 1.64),  # 1
    (-3.4064, 0.6866, None),
    (INF, 0.282, None),
    (23.879, 0.6227, 1.55),
    (-7.5563, 0.238, None),  # 5
    (-2.6138, 0.6585, 1.55),
    (-0.7911, 0.05, None),
    (1.0171, 0.3861, 1.67),
    (0.5717, 0.4853, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.673, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11073678B2/table-16")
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
lens = build(ROWS, angle=48.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
