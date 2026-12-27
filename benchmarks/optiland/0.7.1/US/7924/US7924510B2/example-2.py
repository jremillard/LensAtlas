"""US7924510B2/example-2: camera lens, 6 elements, 5.74 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.74 / 1.5
HALF_FIELD = 27.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-19.7663, 0.67776, (1.7725, 49.6)),  # 1
    (6.9932, 2.76106, None),
    (INF, 1.87921, (1.801, 35)),
    (-11.5477, 0.1009, None),
    (6.6151, 3.31055, (1.755, 52.3)),  # 5
    (-25.7487, 1.1598, None),
    (INF, 0.50965, None),  # 7: stop
    (-7.6738, 0.60014, (1.92286, 18.9)),
    (7.6738, 0.58827, None),
    (-48.1189, 2.4393, (1.83481, 42.7)),  # 10
    (-7.1134, 0.1, None),
    (9.1161, 2.60791, (1.755, 52.3)),
    (-27.3505, 5.360903, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924510B2/example-2")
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
