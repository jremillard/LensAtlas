"""US12449646B2/example-2: telephoto lens, 17 elements, 130.88 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 130.88 / 1.85
HALF_FIELD = 9.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.578, 7.36, (1.84666, 23.8)),  # 1
    (220.228, 0.18, None),
    (68.777, 7.87, (1.497, 81.5)),
    (233.411, 0.2, None),
    (43.359, 11.52, (1.497, 81.5)),  # 5
    (234.472, 1.97, (1.77047, 29.7)),
    (32.656, 3.99, None),
    (52.867, 9.51, (1.497, 81.5)),
    (-92.081, 1.55, (1.77047, 29.7)),
    (14913.98, 2.35, None),  # 10
    (INF, 2.33, None),  # 11: stop
    (-6588.904, 1.31, (1.618, 63.4)),
    (37.972, 21.92, None),
    (116.582, 1.04, (1.92286, 20.9)),
    (37.606, 5.88, (1.804, 46.5)),  # 15
    (-89.69, 1.73, None),
    (-134.294, 1.68, (1.92286, 20.9)),
    (-69.108, 0.27, None),
    (-96.497, 0.93, (1.91082, 35.3)),
    (46.234, 1.91, None),  # 20
    (40.954, 7.17, (1.62299, 58.2)),
    (-28.195, 1.1, (1.85025, 30.1)),
    (-288.205, 8.98, None),
    (194.608, 5.2, (2.00069, 25.5)),
    (-48.82, 0.29, None),  # 25
    (-92.179, 1.33, (1.6968, 55.5)),
    (27.408, 6.89, (1.7847, 26.3)),
    (139.643, 8.44, None),
    (-28.96, 1.35, (1.497, 81.5)),
    (-84.097, 15.68, None),  # 30
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12449646B2/example-2")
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
