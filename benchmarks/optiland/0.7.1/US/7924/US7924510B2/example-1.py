"""US7924510B2/example-1: camera lens, 6 elements, 5.72 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.72 / 1.5
HALF_FIELD = 27.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-22.8067, 0.68, (1.7725, 49.6)),  # 1
    (6.6697, 3.25, None),
    (194.6, 2.09, (1.801, 35)),
    (-12.6017, 0.17, None),
    (7.0919, 3.51, (1.755, 52.3)),  # 5
    (-25.1463, 1.03, None),
    (INF, 0.72, None),  # 7: stop
    (-8.0947, 0.6, (1.92286, 18.9)),
    (8.0947, 0.57, None),
    (-87.9479, 2.5, (1.83481, 42.7)),  # 10
    (-7.3604, 0.1, None),
    (8.9914, 2.44, (1.755, 52.3)),
    (-61.5502, 5.509695, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924510B2/example-1")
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
