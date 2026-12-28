"""US12782696B2/example-3: camera lens, 7 elements, 15.38 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 15.38 / 1.62
HALF_FIELD = 17.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.9283, 2.0, (1.8042, 46.5)),  # 1
    (37.4558, 0.2, None),
    (14.8826, 1.56, (1.801, 49.35)),
    (25.9267, 1.6, None),
    (-74.7966, 0.6, (1.66083, 25.44)),  # 5
    (9.0588, 1.09, None),
    (INF, 4.823, None),  # 7: stop
    (11.8228, 3.698, (1.84796, 42.67)),
    (-95.0613, 3.03, None),
    (18.2705, 3.99, (1.74443, 49.26)),  # 10
    (-6.8304, 1.0, (1.85451, 25.15)),
    (-40.6708, 1.541, None),
    (-8.52, 0.6, (1.71048, 32.52)),
    (1001.8088, 0.38, None),
    (INF, 0.5, (1.56883, 56.04)),  # 15
    (INF, 1.0, None),
    (INF, 0.5, (1.56883, 56.04)),
    (INF, 0.112, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12782696B2/example-3")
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
