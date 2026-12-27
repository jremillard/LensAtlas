"""US7924510B2/example-8: camera lens, 6 elements, 5.72 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.72 / 2
HALF_FIELD = 27.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-20.1898, 0.64929, (1.7725, 49.6)),  # 1
    (6.0042, 2.83898, None),
    (INF, 0.0, None),  # 3: stop
    (49.2587, 2.27253, (1.801, 35)),
    (-10.7722, 0.16364, None),  # 5
    (7.6889, 4.99743, (1.755, 52.3)),
    (-11.0276, 0.84258, None),
    (-7.3298, 0.72074, (1.92286, 18.9)),
    (7.5457, 0.78085, None),
    (-18.4074, 1.95853, (1.83481, 42.7)),  # 10
    (-7.1618, 0.10516, None),
    (9.4599, 2.45008, (1.788, 47.4)),
    (-29.1004, 5.312076, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924510B2/example-8")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
