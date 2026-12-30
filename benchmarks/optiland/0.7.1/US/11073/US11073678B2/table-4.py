"""Wide-angle lens, 4 elements, 2.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.520832

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-23.4691, 0.045057, -0.019197, 0.0052167, -0.00076811, 4.5151e-05, 0.0, 0.0),
    2: (-35.6117, 0.029072, -0.018661, 0.0076918, -0.0017195, 0.00016378, -2.7175e-06, 0.0),
    4: (18.9378, -0.18549, 1.2514, -10.383, 44.081, -99.693, 94.465, 0.0),
    5: (0.0, 0.012772, -0.16261, 0.8572, -2.6898, 4.9218, -5.3981, 2.4876),
    6: (0.0, 0.26602, -0.32667, 0.31388, 0.23039, -0.47667, 0.27607, -0.055757),
    7: (-2.44, -0.057041, -0.45869, 0.99413, -1.1344, 0.69413, -0.16139, 0.0),
    8: (-1.4876, -0.31758, 0.10736, 0.006433, -0.031927, 0.01375, -0.0018118, 0.0),
    9: (-4.092, -0.13644, 0.053006, -0.015589, 0.0022763, -0.00013653, 2.7792e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.1168, 0.5392, 1.64),  # 1
    (-3.6808, 0.63, None),
    (INF, 0.1278, None),
    (-5.9166, 0.6098, 1.55),
    (-1.5198, 0.4547, None),  # 5
    (-1.2117, 0.723, 1.55),
    (-0.6638, 0.05, None),
    (1.3636, 0.4249, 1.67),
    (0.6216, 0.4301, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.6026, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11073678B2/table-4")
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
lens = build(ROWS, angle=49.32)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
