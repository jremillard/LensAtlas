"""US11307382B2/example-3: camera lens, 8 elements, 82.5 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 82.5 / 1.86
HALF_FIELD = 14.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.147, 5.1, (1.59349, 67)),  # 1
    (299.28, 0.15, None),
    (39.761, 4.86, (1.497, 81.5)),
    (83.75, 6.0, None),
    (31.094, 5.4, (1.59282, 68.6)),  # 5
    (93.251, 0.77, None),
    (179.792, 1.2, (1.738, 32.3)),
    (24.594, 11.37, None),
    (INF, 9.93, None),  # 9: stop
    (77.264, 2.23, (1.804, 46.5)),  # 10
    (-506.205, 2.29, None),
    (-135.339, 1.0, (1.8061, 33.3)),
    (38.836, 1.52, None),
    (38.263, 11.32, (1.74077, 27.8)),
    (-48.146, 10.27, None),  # 15
    (-28.29, 1.6, (1.84666, 23.8)),
    (-134.602, 14.437781, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307382B2/example-3")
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
