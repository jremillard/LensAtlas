"""US8687291B2/example-9: telephoto lens, 17 elements, 488.99 mm, f/5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 488.99 / 5.7
HALF_FIELD = 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (1060.812, 7.87, (1.43387, 95.1)),  # 1
    (-174.666, 0.1, None),
    (70.309, 11.38, (1.43387, 95.1)),
    (223.604, 51.18, None),
    (91.679, 3.7, (1.804, 46.6)),  # 5
    (29.991, 6.82, (1.43387, 95.1)),
    (59.574, 2.0, None),
    (36.875, 8.07, (1.43387, 95.1)),
    (-446.247, 2.0, None),
    (-1295.347, 2.5, (1.60311, 60.6)),  # 10
    (54.53, 39.9, None),
    (INF, 11.0, None),  # 12: stop
    (167.281, 3.33, (1.51742, 52.4)),
    (-64.161, 1.0, None),
    (95.024, 3.3, (1.62588, 35.7)),  # 15
    (-52.904, 2.0, (1.8061, 33.3)),
    (52.977, 4.29, None),
    (102.69, 3.57, (1.80518, 25.4)),
    (-40.53, 1.61, (1.7725, 49.6)),
    (48.97, 2.16, None),  # 20
    (-312.56, 1.5, (1.883, 40.8)),
    (56.932, 3.0, None),
    (53.955, 4.54, (1.6668, 33)),
    (-90.74, 7.61, None),
    (-45.334, 2.0, (1.59282, 68.6)),  # 25
    (23.149, 6.95, (1.6134, 44.3)),
    (-606.529, 6.3, None),
    (75.876, 8.81, (1.65412, 39.7)),
    (-30.138, 1.8, (1.80809, 22.8)),
    (-182.472, 2.5, None),  # 30
    (INF, 2.2, (1.51633, 64.1)),
    (INF, 65.090928, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-407.013, -6.54214e-08, -8.69411e-12, 1.87393e-15, -4.20368e-19, 5.23053e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8687291B2/example-9")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
