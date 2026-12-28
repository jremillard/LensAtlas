"""US12449646B2/example-1: telephoto lens, 17 elements, 130.98 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 130.98 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.412, 7.34, (1.84666, 23.8)),  # 1
    (213.413, 0.18, None),
    (66.92, 8.15, (1.497, 81.5)),
    (229.514, 0.51, None),
    (44.701, 11.3, (1.497, 81.5)),  # 5
    (281.899, 1.98, (1.77047, 29.7)),
    (33.027, 4.18, None),
    (55.707, 9.03, (1.497, 81.5)),
    (-100.128, 1.58, (1.77047, 29.7)),
    (4662.497, 2.47, None),  # 10
    (INF, 2.47, None),  # 11: stop
    (1897.391, 1.36, (1.618, 63.4)),
    (40.127, 24.4, None),
    (163.663, 1.09, (1.92286, 20.9)),
    (35.445, 5.47, (1.804, 46.5)),  # 15
    (-151.559, 1.79, None),
    (-456.177, 1.66, (1.92286, 20.9)),
    (-112.728, 0.49, None),
    (-181.567, 1.0, (1.90043, 37.4)),
    (60.351, 1.95, None),  # 20
    (46.245, 6.03, (1.60311, 60.6)),
    (-57.425, 1.12, (1.85025, 30.1)),
    (795.125, 8.37, None),
    (200.726, 6.27, (2.00069, 25.5)),
    (-51.399, 0.24, None),  # 25
    (-67.989, 1.34, (1.70154, 41.2)),
    (26.381, 8.87, (1.7847, 26.3)),
    (618.647, 8.59, None),
    (-34.376, 1.35, (1.497, 81.5)),
    (-143.287, 15.66, None),  # 30
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12449646B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
