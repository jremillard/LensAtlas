"""US9201219B2/table-41: camera lens, 10 elements, 89.49 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 89.49 / 2.88
HALF_FIELD = 21.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (6222.464, 2.5, (1.6968, 55.5)),  # 1
    (51.279, 21.25, None),
    (61.446, 6.79, (1.8042, 46.5)),
    (1046.985, 4.3, None),
    (78.658, 5.79, (1.59282, 68.6)),  # 5
    (-476.802, 13.17, None),
    (-270.658, 2.0, (1.58913, 61.2)),
    (99.474, 5.71, None),
    (INF, 6.25, None),  # 9: stop
    (-43.405, 1.4, (1.76182, 26.6)),  # 10
    (101.96, 7.14, (1.497, 81.6)),
    (-43.751, 0.25, None),
    (67.056, 5.29, (1.8061, 40.7)),
    (-135.096, 5.68, None),
    (-192.704, 1.5, (1.56732, 42.8)),  # 15
    (63.121, 5.76, None),
    (-310.957, 4.62, (1.8061, 33.3)),
    (-51.98, 4.29, None),
    (-47.283, 1.45, (1.51742, 52.2)),
    (-116.387, 71.591495, None),  # 20
]

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.612e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-41")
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
