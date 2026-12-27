"""US11927723B2/example-1: wide-angle lens, 7 elements, 10.197 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10.197 / 2.47
HALF_FIELD = 70.536

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.124, 2.3, (1.55332, 71.7)),  # 1
    (20.26, 6.75, None),
    (-143.7, 0.8, (1.58144, 40.8)),
    (7.535, 11.88, None),
    (3213.533, 1.0, (1.7725, 49.6)),  # 5
    (-15.743, 4.09, None),
    (INF, 4.11, None),  # 7: stop
    (11.989, 1.63, (1.53775, 74.7)),
    (-20.825, 5.43, None),
    (-6.237, 0.42, (1.92286, 18.9)),  # 10
    (-512.318, 0.12, None),
    (24.845, 3.84, (1.76802, 49.2)),
    (-51.714, 0.1, None),
    (9.398, 3.17, (1.85135, 40.1)),
    (4174.072, 2.37, None),  # 15
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.23948e-04, -1.33403e-06, 0.0),
    2: (0.0, 2.82836e-04, -2.77424e-06, 1.95302e-08),
    13: (0.0, -1.03701e-03, 8.02917e-06, 0.0),
    14: (0.0, -5.64284e-04, -3.65221e-06, 0.0),
    15: (0.0, -5.71632e-04, 5.2769e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11927723B2/example-1")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
