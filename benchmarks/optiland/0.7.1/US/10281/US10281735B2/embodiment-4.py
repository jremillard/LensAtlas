"""US10281735B2/embodiment-4: camera lens, 11 elements, 85 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 85 / 1.24
HALF_FIELD = 14.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.0, (1.51633, 64.1)),  # 1
    (INF, 2.0, None),
    (121.371, 3.33, (1.84666, 23.9)),
    (222.042, 0.22, None),
    (69.664, 9.9, (1.497, 81.5)),  # 5
    (-77761.066, 0.15, None),
    (40.105, 12.21, (1.59522, 67.7)),
    (159.244, 2.89, (1.72047, 34.7)),
    (30.35, 6.08, None),
    (67.763, 6.76, (1.7725, 49.6)),  # 10
    (-692.244, 3.65, (1.72047, 34.7)),
    (33.652, 8.02, None),
    (INF, 7.85, None),  # 13: stop
    (-35.775, 1.95, (1.6727, 32.1)),
    (63.478, 10.17, (1.881, 40.1)),  # 15
    (-50.818, 0.15, None),
    (247.394, 4.15, (1.854, 40.4)),
    (-137.022, 0.8, None),
    (257.38, 2.03, (1.71736, 29.5)),
    (74.361, 3.5, (1.881, 40.1)),  # 20
    (602.285, 39.7, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.646456, -1.63519e-07, -2.76686e-11, -4.93289e-14, 1.00681e-17),
    18: (7.88575, 3.04672e-07, 3.32275e-10, -1.04662e-12, 1.27587e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10281735B2/embodiment-4")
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
