"""US9007703B2/example-3: camera lens, 9 elements, 45 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 45 / 2.89
HALF_FIELD = 18.456

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.8272, 3.4, (1.805181, 25.42)),  # 1
    (-1179.92, 0.8, None),
    (-155.456, 1.9, (1.698947, 30.13)),
    (16.7393, 13.0, None),
    (30.1013, 6.1, (1.743997, 44.79)),  # 5
    (-21.1253, 1.5, (1.581439, 40.75)),
    (-84.6331, 2.406, None),
    (INF, 7.2, None),  # 8: stop
    (-21.7172, 1.4, (1.740769, 27.79)),
    (41.7635, 2.0, None),  # 10
    (-37.1989, 3.3, (1.651597, 58.55)),
    (-22.6795, 0.2, None),
    (74.3167, 3.9, (1.740999, 52.64)),
    (-32.1787, 1.102, None),
    (290.1463, 1.6, (1.772499, 49.6)),  # 15
    (25.4736, 0.8, None),
    (26.4901, 3.8, (1.548141, 45.78)),
    (-153.888, 38.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9007703B2/example-3")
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
