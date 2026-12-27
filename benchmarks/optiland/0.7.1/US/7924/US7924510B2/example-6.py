"""US7924510B2/example-6: camera lens, 6 elements, 5.74 mm, f/1.5. Optiland 0.7.1.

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
    (-24.0957, 0.69235, (1.7725, 49.6)),  # 1
    (6.5987, 1.30689, None),
    (-87.8023, 3.25557, (1.80518, 25.4)),
    (-11.278, 1.07704, None),
    (7.1058, 3.35569, (1.7725, 49.6)),  # 5
    (-16.9837, 0.1003, None),
    (INF, 1.14662, None),  # 7: stop
    (-8.0805, 0.61933, (1.92286, 18.9)),
    (8.7376, 0.92867, None),
    (-84.6382, 2.38619, (1.83481, 42.7)),  # 10
    (-7.6128, 0.10001, None),
    (10.9176, 2.16756, (1.83481, 42.7)),
    (-50.7634, 6.226458, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924510B2/example-6")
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
