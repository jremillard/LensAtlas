"""Wide-angle lens, 4 elements, 2.092 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.950909

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-25.685, 0.36343, 0.4158, -6.311, 31.086, -86.915, 148.55, -153.05, 87.331, -21.21),
    3: (-11.296, 1.1169, -3.5058, 56.242, -696.83, 5575.8, -27397.0, 80326.0, -128030.0, 84430.0),
    5: (-13.423, 0.27579, -5.5162, 141.57, -2098.9, 19312.0, -110630.0, 381380.0, -720750.0, 571270.0),
    6: (-83.68, 0.39166, -5.0118, 17.068, -37.231, 54.712, -53.68, 33.828, -12.447, 2.0526),
    7: (-1.7761, 0.30533, -3.0198, 9.6949, -19.405, 25.184, -21.123, 11.04, -3.2663, 0.41694),
    8: (-3.945, 0.47389, -1.5582, 3.5672, -6.1209, 6.9827, -5.0569, 2.2337, -0.54894, 0.057526),
    9: (-0.8541, 0.048276, -1.2308, 1.9858, -2.4341, 2.3379, -1.5071, 0.58754, -0.12389, 0.010806),
    10: (-4.0634, -0.10805, -0.22239, 0.41752, -0.36331, 0.18958, -0.061798, 0.012318, -0.0013761, 6.6241e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.8, None),  # 1
    (2.19, 0.545, 1.67),
    (1.357, 0.255, None),
    (INF, -0.018, None),  # 4: stop
    (3.526, 1.451, 1.5444),  # 5
    (2.913, 0.032, None),
    (1.365, 1.051, 1.5444),
    (-0.947, 0.037, None),
    (2.066, 0.53, 1.67),
    (0.744, 0.443, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.449, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12253653B2/embodiment-4")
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
lens = build(ROWS, angle=47.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
