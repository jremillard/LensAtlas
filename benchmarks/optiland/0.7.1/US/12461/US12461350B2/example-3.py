"""US12461350B2/example-3: telephoto lens, 7 elements, 134.5 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 134.5 / 2
HALF_FIELD = 9.1155

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.6385, 14.0, (1.65722, 53.95)),  # 1
    (-472.514, 3.0, (1.60342, 38.03)),
    (581.3292, 6.697, None),
    (47.6794, 8.0, (1.71999, 50.27)),
    (100.3777, 2.893, None),  # 5
    (455.0701, 3.0, (1.75692, 31.59)),
    (33.8823, 10.0, None),
    (INF, 31.515, None),  # 8: stop
    (-37.4864, 3.0, (1.68893, 31.16)),
    (-888.7196, 6.578, None),  # 10
    (-315.8841, 5.481, (1.76684, 46.78)),
    (-48.1649, 1.0, None),
    (127.262, 3.935, (1.795, 45.31)),
    (-323.149, 63.501005, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12461350B2/example-3")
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
