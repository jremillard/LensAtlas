"""US9007703B2/example-2: camera lens, 9 elements, 40 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 40 / 2.89
HALF_FIELD = 20.479

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.4867, 3.4, (1.805181, 25.42)),  # 1
    (52.7011, 0.3, None),
    (29.4779, 1.9, (1.743997, 44.79)),
    (13.3614, 12.5, None),
    (36.4689, 6.1, (1.772499, 49.6)),  # 5
    (-17.2077, 1.5, (1.548141, 45.78)),
    (118.9407, 2.404, None),
    (INF, 7.2, None),  # 8: stop
    (-25.3642, 1.4, (1.740769, 27.79)),
    (44.3873, 1.7, None),  # 10
    (-58.1179, 3.3, (1.651597, 58.55)),
    (-23.8313, 0.2, None),
    (56.5111, 3.9, (1.740999, 52.64)),
    (-33.0293, 1.1, None),
    (-707.164, 1.6, (1.772499, 49.6)),  # 15
    (38.5522, 0.8, None),
    (58.7991, 3.0, (1.548141, 45.78)),
    (-64.8622, 39.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9007703B2/example-2")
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
