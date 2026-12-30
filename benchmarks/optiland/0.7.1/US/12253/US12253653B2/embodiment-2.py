"""Miniature camera lens, 4 elements, 2.256 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.02545

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-6.3524, 0.51697, 0.24206, -6.328, 31.178, -86.828, 148.45, -152.78, 86.623, -20.755),
    3: (-7.8466, 3.346, -13.62, 69.08, -619.58, 5439.8, -28227.0, 80662.0, -117610.0, 67436.0),
    5: (-20.258, 0.45523, -3.1855, 107.52, -1945.4, 19289.0, -112000.0, 380780.0, -702910.0, 544190.0),
    6: (-49.92, 0.22266, -4.8556, 17.086, -37.256, 54.714, -53.668, 33.824, -12.461, 2.0612),
    7: (-7.743, 0.54243, -2.9982, 9.4267, -19.26, 25.141, -21.139, 11.05, -3.2582, 0.41628),
    8: (-9.9378, 0.854, -1.6727, 3.4969, -6.1315, 6.987, -5.0527, 2.2354, -0.54889, 0.056979),
    9: (-20.891, 0.21718, -1.113, 1.9969, -2.4915, 2.3095, -1.504, 0.58994, -0.12019, 0.010138),
    10: (-9.5803, -0.047307, -0.26527, 0.4132, -0.36344, 0.18931, -0.061961, 0.01229, -0.001339, 0.00012406),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.196, None),  # 1
    (1.003, 0.631, 1.67),
    (0.566, 0.565, None),
    (INF, -0.041, None),  # 4: stop
    (1.671, 1.79, 1.5444),  # 5
    (1.367, 0.023, None),
    (1.083, 0.539, 1.5444),
    (-0.764, 0.026, None),
    (0.541, 0.125, 1.67),
    (0.359, 0.443, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.806, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12253653B2/embodiment-2")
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
lens = build(ROWS, angle=44.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
