"""Wide-angle lens, 6 elements, 1.551 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.64625

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (34.621, 0.98954, -2.4179, 4.8598, -6.8541, 6.194, -3.2248, 0.74025),
    3: (1.659, 1.1727, 0.40216, -23.181, 148.89, -459.12, 725.43, -488.32),
    5: (-7.0445, 0.02685, 0.88749, -19.748, 172.21, -943.08, 2757.8, -3488.6),
    6: (-13.258, -1.0856, 1.7529, -3.6025, -3.1203, 26.892, -51.713, 25.116),
    7: (200.0, -0.60059, -0.71319, 2.3476, -6.4619, 6.3434, -7.7516, 10.698),
    8: (-19.871, 0.14654, -1.93, 7.4112, -15.992, 19.912, -13.497, 3.8959),
    9: (19.547, 0.56129, -2.1336, 6.472, -11.444, 11.625, -6.346, 1.4419),
    10: (-4.8097, 0.29533, -1.6758, 3.5831, -4.7969, 4.4581, -2.4292, 0.54897),
    11: (-40.956, 1.0029, -3.2567, 5.9154, -7.3568, 5.8776, -2.6868, 0.53028),
    12: (-0.96573, 1.2649, -4.2018, 7.4194, -8.1444, 5.5197, -2.1252, 0.35724),
    13: (-2.0337, 0.033337, -2.4109, 4.9966, -5.0882, 2.9152, -0.90534, 0.1195),
    14: (-1.4224, -0.79608, 0.81215, -0.51489, 0.21033, -0.053805, 0.0078155, -0.0004922),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.934, None),  # 1
    (-6.344, 0.238, 1.5444),
    (1.239, 0.696, None),
    (INF, -0.038, None),  # 4: stop
    (2.025, 0.69, 1.5444),  # 5
    (-1.259, 0.176, None),
    (45.714, 0.308, 1.64),
    (2.383, 0.12, None),
    (-8.567, 0.761, 1.5444),
    (-0.814, 0.198, None),  # 10
    (-2.043, 0.522, 1.5444),
    (-1.224, 0.01, None),
    (2.766, 0.275, 1.64),
    (0.79, 0.656, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.214, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11966016B2/embodiment-4")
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
