"""US11092790B2/example-2: camera lens, 8 elements, 34.791 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 34.791 / 1.85
HALF_FIELD = 15.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.30317, 4.66, (1.85151, 40.73)),  # 1
    (56.934, 0.19, None),
    (20.46031, 6.45, (1.618, 63.4)),
    (-63.24, 1.42, (1.57501, 41.51)),
    (10.21454, 7.52, None),  # 5
    (INF, 5.75, None),  # 6: stop
    (-11.17117, 2.77, (1.72342, 38.02)),
    (35.987, 6.0, (1.80401, 46.57)),
    (-17.07431, 0.2, None),
    (INF, 4.86, (1.83481, 42.73)),  # 10
    (-41.60967, 0.2, None),
    (62.73342, 5.13, (1.497, 81.59)),
    (-19.735, 5.27, (1.74001, 28.29)),
    (-40.51807, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),  # 15
    (INF, 10.664, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092790B2/example-2")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
